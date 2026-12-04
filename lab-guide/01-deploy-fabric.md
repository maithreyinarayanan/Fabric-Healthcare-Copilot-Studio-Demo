# Module 1: Fabric Quick Start

**Goal:** deploy and verify the Fabric foundation by importing **one launcher
notebook**. You will inspect the generated ETL notebooks in Module 2, not set
them up individually.

> [!WARNING]
> **Use a new empty workspace, not a working demo or shared backend.**
> If the foundation already exists, [skip to Module 2](02-explore-the-data-foundation.md).
> Leave the launcher's **`allow_non_empty_workspace=False`** protection in place.

## Prerequisites

- A Microsoft Fabric workspace on an **active, approved Fabric F capacity**.
  The source uses **F8 for a modest-scale deployment**; larger capacities provide more headroom for
  faster deployment, concurrent users, and simultaneous Spark, Power BI, and
  RTI workloads.
- Workspace **Admin** or **Member** access.
- A **new empty workspace**; after import, the launcher should be its only item.
- Access from Fabric to this public GitHub repository.

Check the [full prerequisites and licensing](00-prerequisites.md) before starting.
**No local Python installation, repository clone, `.env` file, or GitHub token**
is required for the default public-repository deployment.

> [!NOTE]
> F64 is not required for the RTI scenario. The important F64 licensing
> distinction is Power BI consumption: F64 or higher allows users with a
> Microsoft Fabric Free license to view Power BI content. On smaller F
> capacities, report consumers need the appropriate Power BI Pro or PPU
> license. See [Fabric features by SKU and capacity](https://learn.microsoft.com/fabric/enterprise/fabric-features).

## Deploy Fabric Core

### 1. Download and import the launcher

1. Open [`Healthcare_Launcher.ipynb`](../Healthcare_Launcher.ipynb) on GitHub and
   select **Download raw file**. Save the **`.ipynb`**, not an HTML copy of the page.
2. In [Microsoft Fabric](https://app.fabric.microsoft.com), open the **approved
   empty workspace**. Confirm its name and assigned capacity with the owner.
3. In the workspace toolbar, select **Import > Notebook > From this computer**
   and choose the downloaded file. Labels can vary as Fabric rolls out updates.
4. Open the imported **Healthcare_Launcher** notebook. **Do not select Run all yet.**

![Microsoft Learn screenshot showing Import > Notebook > From this computer in the Fabric workspace toolbar](../docs/images/fabric-notebook-import.png)

*Reference screenshot: [Microsoft Learn, Import existing notebooks](https://learn.microsoft.com/fabric/data-engineering/how-to-use-notebook#import-existing-notebooks).
This shows the import control, not this demo's workspace or a completed deployment.*

### 2. Review the configuration before running

Find the code cell headed **CONFIGURATION — Edit these values**, after
**CELL 1 — Install fabric-launcher**. Review it **before executing the notebook**;
the first code cell installs a package, not the demo configuration.

For the core public-repository route, confirm these values:

```python
GITHUB_OWNER = "mnarayanan_microsoft"
GITHUB_REPO = "Fabric-Healthcare-Copilot-Studio-Demo"
GITHUB_BRANCH = "main"
GITHUB_TOKEN = ""

GENERATE_DATA = True
RUN_PIPELINE = True
UPLOAD_KNOWLEDGE_DOCS = True
DEPLOY_STREAMING = False
```

Use **`main` only after the reviewed changes are published there**. Otherwise
use the owner's reviewed, published branch. **Local worktree edits are not
downloadable by Fabric.** The configuration output should identify the intended
repository and branch.

The core path leaves **`DEPLOY_STREAMING = False`**. The
[RTI walkthrough](../docs/optional/RTI_STREAMING_GUIDE.md) is a separate extension;
do not change this flag on an existing backend to retrofit streaming.

### 3. Run from the top and follow the stages

After confirming the **workspace**, **configuration**, and **cost approval**,
select **Run all**. Run the launcher from the top so installation,
configuration, and initialization occur before deployment. **Do not separately
import or run all notebooks from the `workspace` folder.**

Use the **comment labels inside the cells** below, not the editor's visual cell
position; the notebook also has an unnumbered configuration cell and Cell 8b.

| Launcher cell labels | What happens |
|---|---|
| **Cell 1, CONFIGURATION, Cell 2** | Install the launcher, apply your settings, and initialize with the non-empty-workspace safeguard |
| **Cells 3-5** | Download repository assets, deploy Fabric items, push notebook content, and upload reference documents |
| **Cells 6-7** | Generate synthetic data and execute the full-load pipeline |
| **Cells 8 and 8b** | Create/refresh the Direct Lake model and deploy its Power BI report |
| **Cells 9-11** | Configure ontology/graph assets and inherited Fabric agents, including their source IDs |
| **Cells 12-13** | Run the separate RTI setup only when streaming is enabled |
| **Cell 14** | Organize the deployed workspace items into folders |

The source reports approximately **45-75 minutes** for the complete initial
deployment without streaming, with a clean run observed at about 60 minutes.
These are **source observations, not a guarantee for this fork**; capacity
availability, Spark session startup, and Fabric provisioning affect the total.

The launcher downloads the repository, deploys the workspace artifacts,
generates the synthetic data, runs the data pipeline, refreshes the semantic
model, and configures the inherited Fabric AI experiences.

> [!NOTE]
> **The launcher deploys the Fabric foundation, not the complete Copilot journey.**
> Configure the **two specialists and Studio orchestrator manually** in Modules
> 5-6, then publish and continue through the curated leadership experiences.
> Uploaded reference documents do **not** automatically become Studio knowledge.

### Automatic deployment versus manual preparation

| Item | Launcher behavior | What you do next |
|---|---|---|
| **Semantic model** | **Cell 8** creates it from existing TMDL, patches bindings and attempts refresh | **Required:** inspect the model and manually configure AI schema/instructions in Module 3 |
| **Prebuilt report** | **Cell 8b** attempts PBIX import and rebind | Inspect it if available; **building/customizing dashboards is optional** |
| **Ontology, graph, inherited ontology agent** | **Cell 9** invokes the deployment helpers; **Cell 11** checks inherited agent status | **Required:** inspect actual bindings and a supported relationship path in Module 4 |
| **Our Analytics and Relationship specialists** | Not created by this launcher | **Required manual work:** create/reuse, instruct, test, and publish both in Module 5 |
| **Studio, Microsoft 365, Cowork** | Not configured by this launcher | Complete the integration, publishing, and curated role stages in order |

## Confirm Success

### 4. Verify the results, not just the final message

| Check | Expected evidence |
|---|---|
| **Pipeline** | The actual full-load run started by **Cell 7** succeeded; inspect its activity results |
| **Gold tables** | `lh_gold_curated` contains populated tables such as `dim_patient`, `fact_encounter`, and `fact_claim` |
| **Model — required** | `HealthcareDemoHLS` exists with the intended source binding and successful refresh; inspect its analytical definitions next |
| **Report — optional check** | If using the prebuilt **Healthcare Analytics Dashboard**, confirm visuals contain data; report authoring is not a core lab task |
| **Foundation agent** | Open **HealthcareHLSAgent** and ask `How many patients are there?` |

With the **unchanged default generator**, a successful **full load**, and **no
incremental batches or custom filters**, the agent should return **10,000
patients**. Different data settings change that count; do not rebuild a working
workspace merely to match the example.

This smoke test uses the **inherited combined HLS agent**, not the
semantic-model-only specialist configured in Module 5. For source example prompts, use
[`SAMPLE_QUESTIONS.md`](../docs/scenarios/SAMPLE_QUESTIONS.md).

### If a run fails

**Stop at the first failed cell or activity and retain its error output.**
A partial deployment may already have created items. Do not blindly rerun the
whole launcher or disable the empty-workspace protection to get past a failure.

| Symptom | First check |
|---|---|
| **File will not import as a notebook** | Download the raw **`.ipynb`**, not the GitHub HTML page |
| **Non-empty-workspace warning** | Confirm you chose the authorized empty workspace; existing-backend users skip deployment |
| **Package installation or permission error** | Read **Cell 1** output and verify runtime/network or workspace access with the owner; do not paste unreviewed install workarounds |
| **Pipeline or model failure** | Inspect **Cell 7** and the first failed pipeline activity, then **Cell 8** and model source/refresh |
| **Report-only problem** | Inspect **Cell 8b** and report binding; do not rebuild dashboards to satisfy the core AI path. Have the owner verify that all required deployment stages completed |

Recovery of a partially deployed workspace should be agreed with its owner,
not handled by deleting shared items or bypassing safeguards.

## Common Configuration

Keep the core defaults unless the owner has selected a different route. The
table explains the settings shown above.

| Setting | Default | Use it to |
|---|---|---|
| `GITHUB_OWNER` | `mnarayanan_microsoft` | Deploy from a fork or another owner |
| `GITHUB_REPO` | `Fabric-Healthcare-Copilot-Studio-Demo` | Select a different repository |
| `GITHUB_BRANCH` | `main` | Test a feature or release branch |
| `GENERATE_DATA` | `True` | Generate a fresh synthetic dataset |
| `RUN_PIPELINE` | `True` | Run the full Bronze-to-Gold pipeline |
| `UPLOAD_KNOWLEDGE_DOCS` | `True` | Upload healthcare knowledge documents |
| `DEPLOY_STREAMING` | `False` | Add the optional RTI experience |

The optional [deployment YAML](../deployment.yaml) has separate source settings;
check those too if using that entry point. Keep `GITHUB_TOKEN` empty for the
public repository and never commit credentials.

If GitHub is blocked by your network, fork or mirror the repository to an
approved location and update the repository settings in the launcher.

> [!WARNING]
> **Do not rerun deployment on an existing backend to change streaming.**
> The inherited non-streaming path can delete existing RTI items. Do not enable
> a non-empty-workspace override to reuse a working backend.

## Repeatable Demo Data

The default data contract uses seed `42` and reference date `2026-11-07`.
Every clean deployment from the same repository version therefore starts with
the same patients, dates, measures, and documented demo stories.

Incremental pipeline runs create deterministic numbered daily batches. Two
deployments that run the same number of batches receive the same sequence of
changes. Pending files remain under `Files/incremental/` and are reused after a
retry if Silver or Gold fails. Only after the full Bronze-to-Gold chain succeeds
are completed batches moved to `Files/processed/`. IDs continue across batches,
and a later full rebuild replays the retained incremental history.


## Continue the walkthrough

The default F8 example above is inherited modest-scale guidance, not a measured
sizing guarantee for this fork. Review the
[complete prerequisites](00-prerequisites.md), including Copilot licensing.

**Already have the foundation?** Skip deployment. Confirm the curated data,
`HealthcareDemoHLS`, and `Healthcare_Demo_Ontology_HLS` with their owners, then
continue without regenerating data, connecting Git, or migrating an ontology.

**Checkpoint:** populated Gold tables, a deployed/refreshed model, ontology/graph
deployment results to inspect, and a verified foundation-agent result.
The dashboard-authoring and RTI extensions are not required. For failures, inspect the first failed activity in
`PL_Healthcare_Master`; resolve source/model access before proceeding.

[Previous: prerequisites](00-prerequisites.md) | [Next: data foundation](02-explore-the-data-foundation.md)
