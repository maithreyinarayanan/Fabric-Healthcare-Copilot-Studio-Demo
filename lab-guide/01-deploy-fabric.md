# Module 1: Deploy and verify the Fabric foundation

- **Outcome:** one deployed synthetic-data foundation with actual run evidence.
- **Who:** Fabric builder and workspace owner.
- **Before:** complete [Module 0](00-prerequisites.md); only the imported launcher may be in the target.

> [!WARNING]
> Do not run deployment against a working backend, disable the empty-workspace
> safeguard, or rerun the whole notebook after a partial failure.
> Existing-backend users confirm the foundation checks below with its owner,
> then [prepare the model for AI](03-prepare-semantic-model-for-ai.md).

## Before starting

Use the workspace and runtime approved in [Module 0](00-prerequisites.md).
Only the imported launcher may be present.

No local Python, clone, `.env`, private-repository access or GitHub token is
required. No tenant resource is created from the GitHub settings page.

<a id="deploy-fabric-core"></a>

## 1. Import the raw notebook

1. Open [`Healthcare_Launcher.ipynb`](../Healthcare_Launcher.ipynb) from this
   repository's **main** branch. Select **Download raw file**.
2. In [Fabric](https://app.fabric.microsoft.com), open the approved disposable
   workspace and confirm its tenant and capacity.
3. Select **Import > Notebook > From this computer**, then the `.ipynb`.
   Do not import a GitHub HTML page or the entire `workspace` directory.
4. Open **Healthcare_Launcher**. Do not run it yet.

![Microsoft Learn reference screenshot of the notebook import control](../docs/images/fabric-notebook-import.png)

*See [Microsoft Learn: import an existing notebook](https://learn.microsoft.com/fabric/data-engineering/how-to-use-notebook#import-existing-notebooks)
for the current import controls.*

**You should see:** one imported **Healthcare_Launcher** notebook in the approved
workspace. **If not:** check that you downloaded raw `.ipynb` content, not HTML;
do not import all the technical assets individually.

## 2. Review configuration and authorize the target

Find **CONFIGURATION - Your workspace**, after the package-install cell.
Only two settings need your input. Copy the workspace ID from your intended
workspace URL/settings into the configuration; keep that ID in your private
run record, not a public issue or commit.

```python
EXPECTED_WORKSPACE_ID = ""     # Fill in the approved target's workspace ID
CONFIRM_NEW_WORKSPACE = False  # Set True AFTER target, costs and scope review
```

The notebook already points to the public
**maithreyinarayanan/Fabric-Healthcare-Copilot-Studio-Demo** repository on
**main**. Leave its source settings and deployment options unchanged.
You do not replace an author's account name, edit ETL notebook code or
supply a GitHub token.

Before setting `CONFIRM_NEW_WORKSPACE=True`, confirm that this is the intended
empty workspace and approve synthetic-only scope and billable work. The
preflight matches the current notebook **by ID**, reads every inventory page,
and stops if access/context is missing or any other item is present.

The package installs first; Cell 2 is a read-only source/target preflight before
Fabric item deployment. It resolves your ref to one full commit; all later
source downloads use that commit. Keep the logged revision for troubleshooting.
Public deployment deliberately rejects a non-empty `GITHUB_TOKEN`.

**You should see:** your approved target ID and `CONFIRM_NEW_WORKSPACE=True`,
with the preset source and deployment options unchanged. **If not:** correct
the target before **Run all**.

## 3. Run from the top

After review, use **Run all**. Follow the comment labels, not visual positions:
there is an unnumbered configuration cell and Cell 8b.

<details>
<summary>Cell-by-cell reference: what the launcher runs</summary>

| Labels | Action | Evidence to inspect |
|---|---|---|
| Cell 1 | Install pinned launcher on supported Python | Installed version/runtime; retain dependency output |
| Configuration, Cell 2 | Resolve public source, check target, initialize | Correct immutable source and inventory containing only this notebook |
| Cells 3-4 | Deploy item definitions and push notebook code | Successful operations and notebook source read-back |
| Cell 5 | Upload reference files only if enabled | Optional; files do not automatically configure agent knowledge retrieval |
| Cells 6-7 | Generate synthetic files, trigger the full-load pipeline | Actual generator run and the exact pipeline job/activity results |
| Cell 8 | Bind/create the Direct Lake model and refresh | Correct Gold source and successful refresh |
| Cell 8b | Import/rebind PBIX only if enabled | Optional report outcome, not proof of model correctness |
| Cell 9 | Deploy ontology, graph and `HealthcareOntologyAgent`; run graph notebook | Actual bindings, successful data load/query and supported path |
| Cells 10-11 | Bind inherited HLS sources and check ontology agent | Correct IDs and present inherited agents; query testing remains required |
| Cells 12-13 | RTI only when enabled | Separate optional extension; leave off for the required route |
| Cell 14 | Organize items and show inventory | Inventory is not end-to-end acceptance |

</details>

The staged library can include inactive RTI notebook/pipeline definitions even
when streaming is off. The launcher no longer deletes items by name/prefix to
hide them. It does not run those workloads or provision streaming capacity
features with the flag off.

The launcher leaves **Prep data for AI** and **your two data agents** as
hands-on learning steps. You will create Analytics over the semantic model
and Relationship over the ontology in Module 5. It does not configure
Studio, channels or Cowork. It never replaces an incompatible ontology or
deletes an existing model/report to recover. A model that already exists is a
reason to inspect the partial deployment, not permission to recreate it.

**You should see:** successful required operations through the labeled cells.
**If not:** stop at the first failure and use the checks below; do not rerun
individual ETL notebooks or the whole launcher as a shortcut.

## 4. Verify the foundation

Inspect the actual runs and source results; keep your notes private.

- **Generator:** open the child run and confirm it succeeded.
- **Pipeline:** open the Cell 7-triggered `PL_Healthcare_Master` run; confirm
  the master and all required child activities succeeded.
- **Data:** find four lakehouses and populated Gold `dim_patient`,
  `fact_encounter`, `fact_claim` and remaining required tables. Check keys/grain.
- **Model:** confirm `HealthcareDemoHLS` uses your Gold source and refreshed
  successfully. Compare a measure with its source.
- **Ontology/graph:** inspect workspace bindings, populated Patient nodes,
  all configured nodes and a supported Patient/Encounter/Provider path.
- **Foundation agent:** ask `HealthcareHLSAgent`: `How many patients are there?`
  Compare the answer with your source/model.

The unchanged initial generator uses **10,000 patients**, seed **42** and
reference date **2026-11-07**. The window ends at that reference date, not today.
Record dependency versions too: fixed seeds alone do not ensure identical data
across library versions. Custom settings, SCD versions, filters and incremental
runs change comparisons; count the declared patient grain, not arbitrary rows.

Inherited **HealthcareHLSAgent** and **HealthcareOntologyAgent** are not the
Analytics and Relationship data agents created in Module 5. Their presence does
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
and [safe recovery/cleanup](08-reconcile-and-cleanup.md). Your own workspace/tenant
administrator handles access and recovery; original-author assistance is not a
setup prerequisite.

The [YAML](../deployment.yaml) is advanced artifact configuration, **not an
equivalent end-to-end route**. It does not implement these preflight, ETL,
binding, ontology and verification steps by itself.

**You should see:** successful pipeline/model runs, populated Gold tables and
a working ontology path. **If not:** resolve the failing layer using the checks above.

**Want to learn more about the data?** Take the
[optional Module 2 tour](02-explore-the-data-foundation.md). It explains the
notebook/pipeline chain without running it again.

[Back: readiness](00-prerequisites.md) | **[Continue: Module 3 - prepare the model for AI](03-prepare-semantic-model-for-ai.md)**
