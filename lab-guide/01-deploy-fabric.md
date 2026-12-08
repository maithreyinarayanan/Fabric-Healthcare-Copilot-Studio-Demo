# Module 1: Deploy and verify the Fabric foundation

**Required. Goal:** import one launcher into a dedicated empty workspace, deploy
synthetic data and verify the actual results. This is a **deployment candidate,
not yet end-to-end Fabric-verified**; use the [acceptance checklist](../docs/reference/VALIDATION.md).

> [!WARNING]
> Do not run deployment against a working backend, disable the empty-workspace
> safeguard, or rerun the whole notebook after a partial failure.
> Existing-backend users [start with read-only exploration](02-explore-the-data-foundation.md).

## Before starting

Complete [Module 0](00-prerequisites.md). Confirm your own tenant, active approved
capacity, workspace Admin/Member deployment access, spending owner and permitted
outbound GitHub/PyPI access. Only the imported launcher may be present.

The pinned launcher package declares **Python 3.10-3.12**. Select a Fabric
runtime in that range with your tenant administrator. The notebook refuses an
unsupported Python version instead of forcing installation; a compatible Python
version alone does not establish Fabric workload compatibility.

No local Python, clone, `.env`, private-repository access or GitHub token is
required. No tenant resource is created from the GitHub settings page.

<a id="deploy-fabric-core"></a>

## 1. Import the raw notebook

1. Open [`Healthcare_Launcher.ipynb`](../Healthcare_Launcher.ipynb) on the
   **reviewed published branch or release**. Select **Download raw file**.
2. In [Fabric](https://app.fabric.microsoft.com), open the approved disposable
   workspace and confirm its tenant and capacity.
3. Select **Import > Notebook > From this computer**, then the `.ipynb`.
   Do not import a GitHub HTML page or the entire `workspace` directory.
4. Open **Healthcare_Launcher**. Do not run it yet.

![Microsoft Learn reference screenshot of the notebook import control](../docs/images/fabric-notebook-import.png)

*Product reference, not this project's execution evidence:
[Microsoft Learn notebook import](https://learn.microsoft.com/fabric/data-engineering/how-to-use-notebook#import-existing-notebooks).
Actual controls can vary by tenant.*

## 2. Review configuration and authorize the target

Find **CONFIGURATION - Edit these values** (the notebook may show a long dash),
after the package-install cell. Copy the workspace ID from your intended
workspace URL/settings into the configuration; keep that ID in your private
run record, not a public issue or commit.

```python
GITHUB_OWNER = "maithreyinarayanan"
GITHUB_REPO = "Fabric-Healthcare-Copilot-Studio-Demo"
GITHUB_BRANCH = "main"          # Or the reviewed published branch/full commit
GITHUB_TOKEN = ""              # Public sources: no GitHub token

EXPECTED_WORKSPACE_ID = ""     # Fill in the approved target's workspace ID
CONFIRM_NEW_WORKSPACE = False  # Set True AFTER target, costs and scope review

GENERATE_DATA = True
RUN_PIPELINE = True
UPLOAD_KNOWLEDGE_DOCS = False
DEPLOY_REPORT = False
DEPLOY_STREAMING = False
```

Use `main` only after your reviewed candidate is published there. When testing
an unmerged candidate, download its notebook **and** use its published branch
or commit here. Local changes are not downloadable from Fabric.

Before setting `CONFIRM_NEW_WORKSPACE=True`, confirm that this is the intended
empty workspace and approve synthetic-only scope and billable work. The
preflight matches the current notebook **by ID**, reads every inventory page,
and stops if access/context is missing or any other item is present.

The package installs first; Cell 2 is a read-only source/target preflight before
Fabric item deployment. It resolves your ref to one full commit; all later
source downloads use that commit. Keep the logged revision for troubleshooting.
Public deployment deliberately rejects a non-empty `GITHUB_TOKEN`.

## 3. Run from the top

After review, use **Run all**. Follow the comment labels, not visual positions:
there is an unnumbered configuration cell and Cell 8b.

| Labels | Action | Evidence to inspect |
|---|---|---|
| Cell 1 | Install pinned launcher on supported Python | Installed version/runtime; retain dependency output |
| Configuration, Cell 2 | Resolve public source, check target, initialize | Correct immutable source and inventory containing only this notebook |
| Cells 3-4 | Deploy item definitions and push notebook code | Successful operations and notebook source read-back |
| Cell 5 | Upload reference files only if enabled | Optional; files do not automatically configure agent knowledge retrieval |
| Cells 6-7 | Generate synthetic files, trigger the full-load pipeline | Actual generator run and the exact pipeline job/activity results |
| Cell 8 | Bind/create the Direct Lake model and refresh | Correct Gold source and successful refresh |
| Cell 8b | Import/rebind PBIX only if enabled | Optional report outcome, not proof of model correctness |
| Cell 9 | Deploy definition-backed ontology, verify child graph/path, run graph notebook | Supported generation, actual bindings, successful data load/query and no omitted configured nodes |
| Cells 10-11 | Bind inherited HLS sources and check ontology agent | Correct IDs and present inherited agents; query testing remains required |
| Cells 12-13 | RTI only when enabled | Separate optional extension; leave off for the required route |
| Cell 14 | Organize items and show inventory | Inventory is not end-to-end acceptance |

The staged library can include inactive RTI notebook/pipeline definitions even
when streaming is off. The launcher no longer deletes items by name/prefix to
hide them. It does not run those workloads or provision streaming capacity
features with the flag off.

The launcher does **not** configure model Prep for AI, your two specialists,
Studio, channels or Cowork. It never replaces an incompatible ontology or
deletes an existing model/report to recover. A model that already exists is a
reason to inspect the partial deployment, not permission to recreate it.

## 4. Verify the foundation

Record evidence in an approved private run log. Do not accept a final printed
message, HTTP 202, visible item or reference screenshot as proof of completion.

| Required check | Expected result |
|---|---|
| Generator | Actual child run succeeded; no ignored result-parsing exception |
| Pipeline | The Cell 7-triggered `PL_Healthcare_Master` job and all required child activities succeeded |
| Data | Four lakehouses; populated Gold `dim_patient`, `fact_encounter`, `fact_claim` and remaining required tables; check keys/grain |
| Model | `HealthcareDemoHLS` points to your Gold source, refreshed successfully and produces trusted measure results |
| Ontology | Stored definition/bindings are correct for your workspace; supported child graph has populated Patient nodes and a real Patient/Encounter/Provider path |
| Graph notebook | All configured nodes passed; successful data readiness and count/path queries |
| Foundation agent | Ask `HealthcareHLSAgent`: `How many patients are there?`; compare with source/model evidence |

The unchanged initial generator uses **10,000 patients**, seed **42** and
reference date **2026-11-07**. The window ends at that reference date, not today.
Record dependency versions too: fixed seeds alone do not ensure identical data
across library versions. Custom settings, SCD versions, filters and incremental
runs change comparisons; count the declared patient grain, not arbitrary rows.

Inherited **HealthcareHLSAgent** and **HealthcareOntologyAgent** are not the
Analytics and Relationship specialists created in Module 5. Their presence does
not prove those later agents work.

## If anything fails

Stop at the **first failed cell/activity**. Preserve its sanitized error,
operation/job ID privately, HTTP status, destination service and source revision.
Do not paste bearer tokens, Authorization headers or a full unredacted notebook.

| Symptom | Safe next check |
|---|---|
| GitHub 404 / download denied | Public owner, published ref/path and network; no PAT needed |
| GitHub 403/429 or HTML instead of code | Rate-limit/response headers, proxy/outbound policy and content type |
| Fabric token or access failure | Intended Microsoft tenant/account, workspace/item roles and service settings |
| Preflight cannot inspect inventory | Fix read access/context; never proceed with an unknown target |
| Generator/pipeline failure | Inspect actual child run and first failed activity/lakehouse binding |
| Model refresh failure | Inspect Cell 8 source/refresh job; do not delete the model |
| Ontology generation/path failure | Tenant feature/API compatibility, bindings and actual queries; do not migrate/recreate to force success |
| Report-only issue | Skip the optional exercise only after required model checks pass |

Use the [layer-specific troubleshooting guide](../docs/reference/TROUBLESHOOTING.md)
and [safe recovery/cleanup](09-cleanup.md). Your own workspace/tenant
administrator handles access and recovery; original-author assistance is not a
setup prerequisite.

The [YAML](../deployment.yaml) is advanced artifact configuration, **not an
equivalent end-to-end route**. It does not implement these preflight, ETL,
binding, ontology and verification steps by itself.

**Checkpoint:** all required foundation evidence is present. If blocked, record
the gap and do not claim a full deployment.

[Previous: readiness](00-prerequisites.md) | [Next: explore notebooks and data](02-explore-the-data-foundation.md) | [Cleanup](09-cleanup.md)
