"""Read-only deployment preflight and anonymous, revision-bound source access."""

import base64
import json
import re
from urllib.parse import quote, urlencode, urlparse
from uuid import UUID

import requests


class PublicRepository:
    def __init__(self, owner, repo, revision, get=requests.get):
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", owner):
            raise ValueError("Invalid public repository owner")
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", repo):
            raise ValueError("Invalid public repository name")
        if not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise ValueError("Resolve the source to a full commit SHA before downloading")
        self.owner, self.repo, self.revision = owner, repo, revision
        self._get = get

    @classmethod
    def resolve(cls, owner, repo, ref, get=requests.get):
        if re.fullmatch(r"[0-9a-f]{40}", ref):
            return cls(owner, repo, ref, get)
        # Validate owner/name before constructing a URL.
        cls(owner, repo, "0" * 40, get)
        response = get(
            f"https://api.github.com/repos/{owner}/{repo}/commits/{quote(ref, safe='')}",
            timeout=60,
        )
        response.raise_for_status()
        return cls(owner, repo, response.json()["sha"], get)

    def read(self, path):
        if path.startswith("/") or any(p in ("", ".", "..") for p in path.split("/")):
            raise ValueError(f"Invalid repository-relative path: {path}")
        url = (
            f"https://raw.githubusercontent.com/{self.owner}/{self.repo}/"
            f"{self.revision}/{quote(path, safe='/')}"
        )
        response = self._get(url, timeout=120)
        response.raise_for_status()
        content = response.content
        if not content or content.lstrip().lower().startswith((b"<!doctype html", b"<html")):
            raise RuntimeError(f"Expected repository asset, not empty/HTML content: {path}")
        return content

    def text(self, path):
        return self.read(path).decode("utf-8-sig")

    def json(self, path):
        return json.loads(self.text(path))


def workspace_items(workspace_id, get):
    """Read the complete inventory; never treat an unreadable page as empty."""
    UUID(workspace_id)
    base = f"https://api.fabric.microsoft.com/v1/workspaces/{workspace_id}/items"
    url, visited, items, ids = base, set(), [], set()
    while url:
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.netloc != "api.fabric.microsoft.com":
            raise RuntimeError("Unexpected Fabric inventory continuation host")
        if parsed.path != urlparse(base).path or url in visited:
            raise RuntimeError("Invalid or repeated Fabric inventory continuation")
        visited.add(url)
        response = get(url)
        response.raise_for_status()
        page = response.json()
        if not isinstance(page.get("value"), list):
            raise RuntimeError("Fabric inventory response has no item list")
        for item in page["value"]:
            if not all(isinstance(item.get(k), str) and item[k] for k in ("id", "type", "displayName")):
                raise RuntimeError("Fabric inventory contains an incomplete item")
            if item["id"] in ids:
                raise RuntimeError("Fabric inventory contains duplicate item IDs")
            ids.add(item["id"])
            items.append(item)
        url = page.get("continuationUri")
        if not url and page.get("continuationToken"):
            url = base + "?" + urlencode({"continuationToken": page["continuationToken"]})
    return items


def require_empty_workspace(context, expected_workspace_id, confirmed, get):
    workspace_id = context.get("currentWorkspaceId", "")
    notebook_id = context.get("currentNotebookId", "")
    if not confirmed:
        raise RuntimeError("Review target, costs and synthetic-only scope; set CONFIRM_NEW_WORKSPACE=True")
    if not expected_workspace_id or workspace_id.lower() != expected_workspace_id.lower():
        raise RuntimeError("EXPECTED_WORKSPACE_ID must match the intended current workspace")
    UUID(workspace_id)
    UUID(notebook_id)
    items = workspace_items(workspace_id, get)
    if len(items) != 1 or items[0]["id"].lower() != notebook_id.lower() or items[0]["type"] != "Notebook":
        raise RuntimeError(
            "Deployment blocked: workspace must contain only this imported launcher. "
            "Do not override the guard or rerun a partial deployment."
        )
    return workspace_id


def verify_notebook_content(expected_json, parts):
    part = next((p for p in parts if p["path"] == "notebook-content.ipynb"), None)
    if not part:
        raise RuntimeError("Fabric did not return the deployed ipynb content")
    actual = json.loads(base64.b64decode(part["payload"]).decode("utf-8-sig"))
    expected = json.loads(expected_json)

    def sources(notebook):
        return [
            (cell["cell_type"], "".join(cell.get("source", [])).strip())
            for cell in notebook["cells"]
        ]

    if not expected["cells"] or sources(actual) != sources(expected):
        raise RuntimeError("Notebook read-back does not match the deployed source")
