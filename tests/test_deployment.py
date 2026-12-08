import base64
import ast
import contextlib
import io
import json
from pathlib import Path
import re
import sys
import types
import unittest
from unittest.mock import Mock, patch

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from deployment_safety import (
    PublicRepository, require_empty_workspace, verify_notebook_content, workspace_items,
)
from deploy_ontology_agent import (
    FabricClient, deploy, deploy_ontology, fetch_curated_config, refresh_graph, verify_graph,
)

WORKSPACE = "10000000-0000-0000-0000-000000000001"
NOTEBOOK = "20000000-0000-0000-0000-000000000002"
SHA = "a" * 40


def response(body=None, status=200, headers=None, content=None):
    result = requests.Response()
    result.status_code = status
    result.headers.update(headers or {})
    result._content = content if content is not None else json.dumps(body).encode()
    result.url = "https://example.invalid/test"
    return result


class SourceTests(unittest.TestCase):
    def test_ref_resolution_freezes_downloads_without_authentication(self):
        get = Mock(side_effect=[response({"sha": SHA}), response(content=b'{"version":1}')])
        source = PublicRepository.resolve("owner", "repo", "review/branch", get)
        self.assertEqual(source.json("a folder/config.json"), {"version": 1})
        self.assertIn("review%2Fbranch", get.call_args_list[0].args[0])
        self.assertIn(f"/{SHA}/a%20folder/config.json", get.call_args_list[1].args[0])
        for call in get.call_args_list:
            self.assertNotIn("headers", call.kwargs)
            self.assertGreater(call.kwargs["timeout"], 0)

    def test_asset_errors_and_html_are_not_success(self):
        for result in (response(status=404), response(content=b"<!DOCTYPE html><html>Sign in</html>"), response(content=b"")):
            with self.subTest(status=result.status_code, content=result.content):
                source = PublicRepository("owner", "repo", SHA, Mock(return_value=result))
                with self.assertRaises((requests.HTTPError, RuntimeError)):
                    source.read("ontology/manifest.json")

    def test_invalid_revision_or_path_never_downloads(self):
        get = Mock()
        with self.assertRaises(ValueError):
            PublicRepository("owner", "repo", "main", get)
        source = PublicRepository("owner", "repo", SHA, get)
        for path in ("../other", "/absolute", "ontology/../other"):
            with self.assertRaises(ValueError):
                source.read(path)
        get.assert_not_called()

    @patch("deploy_ontology_agent.PublicRepository.resolve")
    def test_curated_guidance_failure_is_not_generic_fallback(self, resolve):
        resolve.return_value.json.side_effect = requests.HTTPError("404")
        with self.assertRaises(requests.HTTPError):
            fetch_curated_config("owner", "repo", SHA)


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.context = {"currentWorkspaceId": WORKSPACE, "currentNotebookId": NOTEBOOK}
        self.launcher = {"id": NOTEBOOK, "type": "Notebook", "displayName": "Launcher"}

    def test_only_current_notebook_by_id_is_allowed(self):
        get = Mock(return_value=response({"value": [self.launcher]}))
        self.assertEqual(require_empty_workspace(self.context, WORKSPACE, True, get), WORKSPACE)
        other = dict(self.launcher, id="30000000-0000-0000-0000-000000000003")
        get.return_value = response({"value": [other]})
        with self.assertRaises(RuntimeError):
            require_empty_workspace(self.context, WORKSPACE, True, get)

    def test_confirmation_target_and_context_fail_closed(self):
        get = Mock()
        for context, target, confirmed in (
            (self.context, WORKSPACE, False),
            (self.context, "", True),
            (self.context, NOTEBOOK, True),
            ({"currentWorkspaceId": WORKSPACE}, WORKSPACE, True),
        ):
            with self.subTest(context=context, target=target, confirmed=confirmed):
                with self.assertRaises((ValueError, RuntimeError)):
                    require_empty_workspace(context, target, confirmed, get)
        get.assert_not_called()

    def test_later_page_prevents_false_empty_result(self):
        get = Mock(side_effect=[
            response({"value": [self.launcher], "continuationToken": "next / page"}),
            response({"value": [{"id": "other", "type": "Lakehouse", "displayName": "Existing"}]}),
        ])
        with self.assertRaises(RuntimeError):
            require_empty_workspace(self.context, WORKSPACE, True, get)
        self.assertIn("continuationToken=next+%2F+page", get.call_args_list[1].args[0])

    def test_unreadable_or_malformed_inventory_never_counts_as_empty(self):
        for result in (response(status=403), response({}), response({"value": [{}]})):
            with self.subTest(status=result.status_code):
                with self.assertRaises((requests.HTTPError, RuntimeError)):
                    workspace_items(WORKSPACE, Mock(return_value=result))

    def test_untrusted_or_repeated_continuation_is_rejected(self):
        for continuation in ("https://github.com/items", f"https://api.fabric.microsoft.com/v1/workspaces/{WORKSPACE}/items"):
            get = Mock(return_value=response({"value": [], "continuationUri": continuation}))
            with self.assertRaises(RuntimeError):
                workspace_items(WORKSPACE, get)
            self.assertEqual(get.call_count, 1)


class OperationTests(unittest.TestCase):
    @patch("deploy_ontology_agent.time.sleep")
    def test_async_http_200_running_does_not_count_as_completed(self, sleep):
        client = FabricClient("fabric-secret", WORKSPACE)
        client.request = Mock(side_effect=[
            response({"status": "Running"}),
            response({"status": "Succeeded"}),
            response({"id": "created"}),
        ])
        result = client.lro(response(status=202, headers={"Location": "https://api.fabric.microsoft.com/v1/operations/one"}), "get definition", fetch_result=True)
        self.assertEqual(result.json()["id"], "created")
        self.assertEqual(client.request.call_count, 3)

    @patch("deploy_ontology_agent.time.sleep")
    def test_definition_update_needs_terminal_status_not_a_result_endpoint(self, sleep):
        client = FabricClient("fabric-secret", WORKSPACE)
        client.request = Mock(return_value=response({"status": "Succeeded"}))
        result = client.lro(response(status=202, headers={"Location": "https://api.fabric.microsoft.com/v1/operations/one"}), "update")
        self.assertEqual(result.json()["status"], "Succeeded")
        self.assertEqual(client.request.call_count, 1)

    @patch("deploy_ontology_agent.time.sleep")
    def test_failed_or_untrackable_operations_do_not_succeed(self, sleep):
        client = FabricClient("fabric-secret", WORKSPACE)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertIsNone(client.lro(response(status=202), "create"))
            client.request = Mock(return_value=response({"status": "Failed"}))
            self.assertIsNone(client.lro(response(status=202, headers={"Location": "https://api.fabric.microsoft.com/v1/operations/one"}), "create"))
            client.request = Mock(return_value=response({"status": "Running"}))
            self.assertIsNone(client.lro(response(status=202, headers={"Location": "https://api.fabric.microsoft.com/v1/operations/one"}), "create"))

    def test_fabric_token_cannot_be_sent_to_github(self):
        client = FabricClient("fabric-secret", WORKSPACE)
        with patch("deploy_ontology_agent.requests.request") as request:
            with self.assertRaises(ValueError):
                client.request("GET", "https://raw.githubusercontent.com/owner/repo/main/file")
            request.assert_not_called()

    @patch("deploy_ontology_agent.requests.request")
    def test_token_is_reacquired_for_each_fabric_request(self, request):
        provider = Mock(side_effect=["new-one", "new-two"])
        client = FabricClient("old", WORKSPACE, provider)
        snapshots = []
        request.side_effect = lambda *args, **kwargs: snapshots.append(dict(kwargs["headers"]))
        client.request("GET", "https://api.fabric.microsoft.com/v1/workspaces")
        client.request("GET", "https://api.fabric.microsoft.com/v1/workspaces")
        self.assertEqual([h["Authorization"] for h in snapshots], ["Bearer new-one", "Bearer new-two"])

    def test_incompatible_ontology_is_never_deleted(self):
        client = Mock()
        client.find.return_value = {"id": "existing"}
        client.request.return_value = response({"properties": {"generation": 2}})
        with self.assertRaisesRegex(RuntimeError, "No replacement"):
            deploy_ontology(client, [], "Ontology")
        self.assertEqual([c.args[0] for c in client.request.call_args_list], ["GET"])

    @patch("deploy_ontology_agent.time.sleep")
    def test_graph_requires_tracked_terminal_refresh(self, sleep):
        client = Mock()
        client.items.return_value = [{"id": "graph", "type": "GraphModel", "displayName": "child_12345678"}]
        client.request.return_value = response(status=202)
        with self.assertRaisesRegex(RuntimeError, "Location"):
            refresh_graph(client, "12345678-0000-0000-0000-000000000000")

    def test_patient_count_alone_does_not_verify_relationship_path(self):
        client = Mock()
        client.request.side_effect = [
            response({"status": {"code": "00000"}, "result": {"data": [{"n": 10000}]}}),
            response({"status": {"code": "00000"}, "result": {"data": []}}),
        ]
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(RuntimeError, "path failed"):
                verify_graph(client, "graph")

    @patch("deploy_ontology_agent.fetch_curated_config", side_effect=requests.HTTPError("404"))
    @patch("deploy_ontology_agent.PublicRepository.resolve")
    @patch("deploy_ontology_agent.FabricClient")
    def test_required_download_failure_propagates_before_mutation(self, client, resolve, fetch):
        resolve.return_value.revision = SHA
        utils = Mock()
        utils.runtime.context = {"currentWorkspaceId": WORKSPACE}
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(requests.HTTPError):
                deploy(utils, "owner", "repo", SHA)
        client.return_value.request.assert_not_called()


class NotebookTests(unittest.TestCase):
    def test_imported_launcher_uses_public_main_without_account_edits_or_token(self):
        notebook = json.loads((ROOT / "Healthcare_Launcher.ipynb").read_text(encoding="utf-8"))
        settings = "".join(notebook["cells"][2]["source"])
        preflight = ast.parse("".join(notebook["cells"][3]["source"]))
        bootstrap = next(
            i for i, node in enumerate(preflight.body)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "_bootstrap" for target in node.targets)
        )
        resolve_source = compile(
            ast.Module(body=preflight.body[:bootstrap], type_ignores=[]),
            "launcher-source-preflight", "exec",
        )
        for token, revision in (("", SHA), ("", "main"), ("unexpected-token", SHA)):
            with self.subTest(token_present=bool(token), revision=revision):
                namespace = {}
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(settings, namespace)
                    namespace["GITHUB_TOKEN"] = token
                    with patch("requests.get", return_value=response({"sha": revision})) as get:
                        if token:
                            with self.assertRaisesRegex(RuntimeError, "no GitHub token"):
                                exec(resolve_source, namespace)
                            get.assert_not_called()
                        else:
                            if revision == SHA:
                                exec(resolve_source, namespace)
                                self.assertEqual(namespace["GITHUB_BRANCH"], SHA)
                            else:
                                with self.assertRaisesRegex(RuntimeError, "full source commit SHA"):
                                    exec(resolve_source, namespace)
                            get.assert_called_once_with(
                                "https://api.github.com/repos/maithreyinarayanan/"
                                "Fabric-Healthcare-Copilot-Studio-Demo/commits/main",
                                timeout=60,
                            )

    def test_model_refresh_waits_for_its_own_operation_and_requires_tracking(self):
        notebook = json.loads((ROOT / "Healthcare_Launcher.ipynb").read_text())
        tree = ast.parse("".join(notebook["cells"][9]["source"]))
        loop = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.For) and isinstance(node.target, ast.Name)
            and node.target.id == "attempt"
        )
        code = compile(ast.Module(body=[loop], type_ignores=[]), "model-refresh", "exec")
        for tracked in (True, False):
            with self.subTest(tracked=tracked):
                http = Mock()
                http.post.return_value = response(
                    status=202,
                    headers={"Location": f"https://api.powerbi.com/refreshes/{WORKSPACE}"} if tracked else {},
                )
                http.get.side_effect = [
                    response({"value": []}),
                    response({"value": [{"requestId": NOTEBOOK, "status": "Completed"}]}),
                    response({"value": [{"requestId": WORKSPACE, "status": "Completed"}]}),
                ]
                namespace = {
                    "requests": http, "time": Mock(), "json": json, "re": re,
                    "notebookutils": types.SimpleNamespace(credentials=Mock()),
                    "headers": {}, "refresh_url": "https://api.powerbi.com/refreshes",
                    "MAX_ATTEMPTS": 1, "success": False,
                }
                with contextlib.redirect_stdout(io.StringIO()):
                    if not tracked:
                        with self.assertRaisesRegex(RuntimeError, "trackable operation ID"):
                            exec(code, namespace)
                        http.get.assert_not_called()
                    else:
                        exec(code, namespace)
                        self.assertTrue(namespace["success"])
                        self.assertEqual(http.get.call_count, 3)

    def test_graph_schema_access_failure_cannot_skip_binding_validation(self):
        source = (ROOT / "workspace/NB_Deploy_Graph_Model.Notebook/notebook-content.py").read_text()
        tree = ast.parse(source)
        guard = next(
            node for node in tree.body
            if isinstance(node, ast.If) and isinstance(node.test, ast.UnaryOp)
            and isinstance(node.test.operand, ast.Name) and node.test.operand.id == "_can_validate"
        )
        with self.assertRaisesRegex(RuntimeError, "Cannot read Gold"):
            exec(compile(ast.Module(body=[guard], type_ignores=[]), "graph-bindings", "exec"), {"_can_validate": False})

    def test_graph_async_response_without_location_is_not_success(self):
        source = (ROOT / "workspace/NB_Deploy_Graph_Model.Notebook/notebook-content.py").read_text()
        tree = ast.parse(source)
        function = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "_wait_lro")
        namespace = {}
        exec(compile(ast.Module(body=[function], type_ignores=[]), "graph-poller", "exec"), namespace)
        with self.assertRaisesRegex(RuntimeError, "Location"):
            namespace["_wait_lro"](response(status=202), "create")

    def test_readback_compares_code_not_size_or_success_message(self):
        expected = {"cells": [{"cell_type": "code", "source": ["print('expected')"]}]}
        def part(notebook):
            return [{"path": "notebook-content.ipynb", "payload": base64.b64encode(json.dumps(notebook).encode()).decode()}]
        verify_notebook_content(json.dumps(expected), part(expected))
        with self.assertRaises(RuntimeError):
            verify_notebook_content(json.dumps(expected), part({"cells": []}))

    def test_all_launcher_cells_compile(self):
        notebook = json.loads((ROOT / "Healthcare_Launcher.ipynb").read_text())
        for cell in notebook["cells"]:
            if cell["cell_type"] == "code":
                with self.subTest(cell=cell["id"]):
                    compile("".join(cell["source"]), cell["id"], "exec")

    def test_generation_result_parse_exception_is_failure(self):
        notebook = json.loads((ROOT / "Healthcare_Launcher.ipynb").read_text())
        source = "".join(notebook["cells"][7]["source"])
        utils = Mock()
        utils.notebook.run.side_effect = RuntimeError("NoSuchElementException mssparkutilsrun-result+json")
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(RuntimeError, "confirmed success"):
                exec(source, {"GENERATE_DATA": True, "notebookutils": utils, "_foundation_steps": {}})

    def test_existing_model_is_not_deleted_on_cell_rerun(self):
        notebook = json.loads((ROOT / "Healthcare_Launcher.ipynb").read_text())
        source = "".join(notebook["cells"][9]["source"])
        utils = types.ModuleType("notebookutils")
        utils.credentials = Mock()
        get = Mock(return_value=response({"value": [{"id": "gold", "displayName": "lh_gold_curated"}]}))
        with contextlib.redirect_stdout(io.StringIO()), patch.dict(sys.modules, {"notebookutils": utils}), patch("requests.get", get), patch("requests.delete") as delete:
            with self.assertRaisesRegex(RuntimeError, "Refusing deletion"):
                exec(source, {
                    "notebookutils": utils, "workspace_id": WORKSPACE,
                    "workspace_items": lambda *args: [{"id": "model", "type": "SemanticModel", "displayName": "HealthcareDemoHLS"}],
                    "_inventory_get": Mock(),
                })
            delete.assert_not_called()


if __name__ == "__main__":
    unittest.main()
