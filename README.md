# Fabric Healthcare + Copilot Studio Demo

A synthetic payer/provider healthcare demo that brings **governed analytics**
and **connected-record investigation** into **Microsoft Teams and Microsoft 365
Copilot**, using a custom **Healthcare Intelligence Agent** in Copilot Studio.

The active path reuses an existing Microsoft Fabric workspace. Two specialist
Fabric agents keep metric calculation separate from relationship traversal;
Studio orchestrates them through **Fabric IQ Data MCP**. No separate Foundry
project or search deployment is required.

> **Start here:** check [prerequisites and funding](COPILOT_STUDIO_SETUP_GUIDE.md#prerequisites-and-funding),
> then choose the [Quick Start](#quick-start) path for a **new empty workspace**
> or [skip deployment for an existing workspace](#setup-order-reuse-an-existing-workspace).
> **Do not run the deployment launcher against your existing workspace.**

All data is synthetic. This is a demonstration, not a clinical decision system
or a production PHI/compliance implementation. Agents must not diagnose,
prescribe, recommend clinical actions or guarantee outcomes.

## What the demo does

| Business question | Demo experience |
|---|---|
| Where are denials concentrated? | Rank providers or compare payers using governed denial measures, percentages and supporting claim volumes |
| How is revenue being collected? | Compare billed/paid amounts and collection rates, with the measure definition and period |
| How do outcomes differ from risk? | Summarize actual readmissions separately from predicted readmission risk; compare length of stay in days |
| How do populations compare? | Analyze available demographic, insurance and SDOH attributes and medication adherence by drug class/therapeutic area |
| What records are connected? | Trace a bounded patient, encounter, claim, provider or payer journey through the ontology |
| Can we move from a metric to examples? | Determine an aggregate result first, then retrieve connected examples filtered to that exact result |

Use the [executive runbook](EXECUTIVE_DEMO_RUNBOOK.md) for a short demonstration,
[sample questions](SAMPLE_QUESTIONS.md) for routing checks, and
[provider use cases](PROVIDER_USE_CASES.md) for business context.
[Readmission investigation](POST_DISCHARGE_READMISSION_PREVENTION.md) explains
why historical evidence, risk, medication possession and interventions must not
be conflated.

## Architecture

```mermaid
flowchart TD
    Synthetic["Synthetic healthcare data"] --> Bronze["lh_bronze_raw"]
    Bronze --> Stage["lh_silver_stage"]
    Stage --> ODS["lh_silver_ods"]
    ODS --> Gold["lh_gold_curated"]
    Gold --> Model["HealthcareDemoHLS semantic model"]
    Gold --> Ontology["Healthcare_Demo_Ontology_HLS / graph"]
    Model --> BI["Power BI reporting"]
    Model --> Analytics["HealthcareAnalyticsAgent"]
    Ontology --> Relationship["HealthcareRelationshipAgent"]
    Analytics --> MCP["Fabric IQ Data MCP tools"]
    Relationship --> MCP
    MCP --> Studio["Healthcare Intelligence Agent / Copilot Studio"]
    Studio --> Channels["Teams + Microsoft 365 Copilot"]
    Gold -. optional extension .-> RTI["Simulated events / Eventhouse / KQL / RTI dashboard"]
```

| Component | Responsibility | Not its responsibility |
|---|---|---|
| `HealthcareAnalyticsAgent` | **`HealthcareDemoHLS` semantic model only**: existing governed measures, KPIs, rates, totals, averages, trends, rankings and comparisons | No lakehouse SQL fallback or independent record joins |
| `HealthcareRelationshipAgent` | **`Healthcare_Demo_Ontology_HLS` ontology paths**: explain connections and return bounded connected records; default maximum 10 unless more requested | Not the authoritative source for aggregate KPIs, financial totals, rates, trends or rankings; no independent joins |
| Healthcare Intelligence Agent | Select the right tools and combine grounded answers in Studio | No invented data, ontology edges, clinical advice or unsupported source access |

**Mixed requests:** Analytics runs first. Studio preserves the exact returned
entity/value/population and relevant period/status filters, then grounds the
Relationship request in that result. The final answer separates the
**aggregate finding** from **connected examples**. Examples do not establish the
aggregate denominator. Keyword phrases are routing cues, not a deterministic
dispatch engine.

The approved Analytics revision expands the original eight-table baseline to
**12 selected tables**, adding recorded diagnoses, named medications and
observed prescription fills. Apply and test the [table/field inventory and
instructions](DATA_AGENT_GUIDE.md#step-1---open-the-analytics-agent-and-confirm-its-source)
in Fabric; these repository edits don't change the live agent. Supported
bounded model rows are distinct from ontology journeys. Diagnosis-to-encounter
cohort propagation and hospital-name mapping are not established by this model.
An ontology entity's presence likewise does not prove a particular path works.

## What is included

| Area | Repository assets | How to use them |
|---|---|---|
| Specialist configuration | [DATA_AGENT_GUIDE.md](DATA_AGENT_GUIDE.md) | Approved expanded Analytics selection/instructions, supplied Relationship baseline, tests and troubleshooting |
| Studio experience | [COPILOT_STUDIO_SETUP_GUIDE.md](COPILOT_STUDIO_SETUP_GUIDE.md) | Prerequisites/PAYGO, exact tool-picker path, full orchestration instructions, tests and channel publication |
| Packaged Studio agents | [Fabric MCS Demos solutions and onboarding](solutions/FabricMCSDemos/README.md) | Three agents to try: Revenue Cycle Briefing, Quality Performance and Pharmacy Adherence; downloads, screenshots and setup steps for briefings, reports and reviewed Outlook emails |
| Cowork role plugins | [Quality, Pharmacy and Revenue Cycle Leaders](cowork/README.md) | Three native M365 app-package ZIPs plus editable source, six tailored skills and original icons: question -> investigation -> editable meeting deck or pharmacy review workbook with native host tools; source access remains separately configured |
| Fabric data engineering | `workspace\` lakehouses, generation/ETL notebooks and pipelines | Retained foundation; reuse the deployed version for the core walkthrough |
| Semantic model and reporting | `workspace\HealthcareDemoHLS.SemanticModel\`, report assets and [Power BI guide](POWERBI_DASHBOARD_GUIDE.md) | Governed measures, Direct Lake model and dashboard |
| Model AI preparation | [HLS_AGENT_PREP_FOR_AI.md](HLS_AGENT_PREP_FOR_AI.md) | Model-owner reference for AI schema/business guidance; separate from specialist prompts |
| Ontology and graph | `ontology\`, `data_agents\`, graph-deployment notebook and shared scripts | Retained definitions and bindings; compare to the existing service configuration, do not redeploy for onboarding |
| Optional RTI | `workspace\NB_RTI_*.Notebook\`, `rti_dashboard\`, [streaming](RTI_STREAMING_GUIDE.md) and [dashboard](RTI_DASHBOARD_GUIDE.md) guides | Separate streaming/scoring demonstration, not a prerequisite or a third Studio tool |
| Optional combined HLS agent | [Legacy HLS reference](LEGACY_HLS_DATA_AGENT_GUIDE.md), [legacy instructions](DATA_AGENT_INSTRUCTIONS.md) | Inherited SQL/DAX agent used by the foundation launcher, not either current specialist |
| Shared deployment utilities | `Healthcare_Launcher.ipynb`, `deployment.yaml`, `scripts\`, `tools\` | Optional isolated new-workspace foundation deployment only |
| Healthcare reference material | `healthcare_knowledge\` | Inherited synthetic policy examples, not configured Studio knowledge or clinical authority |

The Fabric definitions and deployment helpers are source controlled. **The two
specialists and Healthcare Intelligence Agent are configured manually using the
guides**; there is no automated deployment of that complete two-specialist
experience. The separate [Fabric MCS Demos packages](solutions/FabricMCSDemos/README.md)
give you three Studio agents to try with HealthcareAnalyticsAgent only.
Start in an approved sandbox and follow the guide to set up credits, allowed
tools and your Fabric/Outlook connections before sharing them.

## Quick Start

| Your starting point | Path |
|---|---|
| Fabric foundation already deployed | Skip **Deploy Fabric Core** below; follow [existing-workspace setup](#setup-order-reuse-an-existing-workspace) |
| Existing Analytics agent; want packaged briefing/report agents | Follow [solution onboarding](solutions/FabricMCSDemos/README.md); no ontology/Relationship agent is required for this separate path |
| No Fabric workspace/capacity or Studio environment yet | Complete [readiness and administrator handoff](COPILOT_STUDIO_SETUP_GUIDE.md#starting-with-no-fabric-or-studio-setup), then the new empty-workspace deployment below |
| New isolated foundation, no command-line setup | Import the launcher in Fabric after reviewing its configuration; specialist/Studio configuration follows separately |

### Prerequisites

Before creating or testing agents, confirm three separate layers:

1. **Fabric:** supported paid capacity, required tenant AI settings, published
   agents and authorized access to their sources. Model editing/Prep for AI
   requires the model owner's appropriate edit access.
2. **Studio:** maker access to the intended environment, applicable licenses and
   approved environment funding. Newer-harness building, Preview, testing and
   evaluations can consume Copilot Credits; a Copilot license alone is not proof
   of funding.
3. **Teams/Microsoft 365:** intended-user licensing, app availability/approval,
   channel publication and data access under the configured authentication mode.
   Publishing alone does not grant these.

Use the canonical [prerequisites and funding checklist](COPILOT_STUDIO_SETUP_GUIDE.md#prerequisites-and-funding)
for current Microsoft references, the user-reported PAYGO resolution and exact
environment-association steps. No blanket free-use, Azure commitment eligibility
or specific billing outcome is assumed.

For a **new foundation deployment**, obtain an empty Fabric workspace on an
approved active capacity with deployment/edit access and permission to import
and run notebooks. The inherited modest-scale F8 example is not a sizing
guarantee; the Fabric tool integration's supported-capacity minimum and
concurrent Spark/Power BI/RTI capacity needs are separate checks. Allow access
to the reviewed GitHub source and arrange cost approval first.

Power BI authors need appropriate Pro/PPU licensing. On capacities below F64,
report viewers also need Pro/PPU (or applicable individual trial); F64+ can
support Free viewers with the appropriate viewer access. A Pro/PPU user license
does not itself provision Fabric capacity. See the canonical prerequisite
section for current Microsoft citations and administrative steps.

No local Python installation, repository clone, `.env` file or GitHub token is
needed for the default public-repository **Fabric notebook** path. This does
not remove Fabric/Studio licensing, permissions or funding requirements.

### Deploy Fabric Core

**New empty workspace only.** The inherited launcher can create/update/delete
items and regenerate data. It is not an upgrade or Studio-configuration tool
for an existing backend.

1. In [Fabric](https://app.fabric.microsoft.com), select **Workspaces > New
   workspace**, enter a name and select **Apply**. Have the authorized owner
   confirm **Workspace settings > Workspace type** uses the approved capacity.
2. Import [Healthcare_Launcher.ipynb](Healthcare_Launcher.ipynb) into that empty
   workspace using the workspace's **Import > Notebook** action (labels can
   vary), then open the notebook.
3. **Before running**, edit the configuration cell to select this repository:
   `GITHUB_OWNER = "mnarayanan_microsoft"`,
   `GITHUB_REPO = "Fabric-Healthcare-Copilot-Studio-Demo"` and the reviewed
   `GITHUB_BRANCH` (`copilot-studio-integration` for this change until merged;
   `main` for the reviewed main revision). The inherited notebook defaults
   still point to its original source; do not run those accidentally.
4. Review the options below, then select **Run all** only for the authorized
   new-workspace deployment.
5. Budget approximately **45-75 minutes** for Fabric Core as inherited planning
   guidance, not a measured guarantee for this branch. Capacity availability,
   Spark session startup, data volume and provisioning can change the duration.
   Optional streaming and manual Studio setup add time.

The launcher downloads the selected repository, deploys workspace artifacts,
generates synthetic data, runs the pipeline, refreshes the semantic model and
configures inherited reporting/agent/ontology assets. It does **not** export or
automatically configure the current two specialists and Studio orchestrator.
Review its item-recreation behavior before execution; do not enable a
non-empty-workspace override to reuse a working backend.

### Confirm Success

After the authorized foundation run completes:

1. Open **Healthcare Analytics Dashboard** and confirm the visuals contain
   data. Inspect failed pipeline activities/model refresh rather than accepting
   a final notebook printout alone.
2. Open the inherited **HealthcareHLSAgent** and ask:
   `How many patients are there?`
3. With the **unchanged default 10,000-patient generator**, successful full
   load and no incremental batches/custom filters, expect **10,000 patients**.
   This is a foundation fixture smoke test, not a promised live count.
4. Inspect the ontology/graph bindings with the owner before relying on
   relationship paths.
5. Continue with the [existing-foundation specialist/Studio sequence](#setup-order-reuse-an-existing-workspace).
   The combined HLS smoke test is **not** the semantic-model-only Analytics
   configuration.

### Common Configuration

Review the notebook's configuration cell before **Run all**:

| Setting | Actual inherited default | Use for this repository |
|---|---|---|
| `GITHUB_OWNER` | `rasgiza` | Set `mnarayanan_microsoft` |
| `GITHUB_REPO` | `Fabric-Payer-Provider-HealthCare-Demo` | Set `Fabric-Healthcare-Copilot-Studio-Demo` |
| `GITHUB_BRANCH` | `main` | Select the reviewed branch: `copilot-studio-integration` for this unmerged change, or reviewed `main` |
| `GITHUB_TOKEN` | Empty | Leave empty for public access; use approved private access only if required; never commit secrets |
| `GENERATE_DATA` | `True` | Generate a fresh synthetic dataset in the new workspace |
| `RUN_PIPELINE` | `True` | Run the Bronze-to-Gold pipeline |
| `UPLOAD_KNOWLEDGE_DOCS` | `True` | Upload reference documents; does not connect them as Studio knowledge |
| `DEPLOY_STREAMING` | `False` | Explicitly select optional RTI for an isolated deployment; false can delete existing RTI items |

[deployment.yaml](deployment.yaml) is a separate optional launcher/CI entry
point with its own inherited owner/repository defaults; inspect it separately
if using that path. If your network blocks GitHub, use an approved mirror of
this supplied baseline/revision and update the configuration; do not assume
that changing the notebook changes every other deployment entry point.

### Repeatable Demo Data

The default generator uses **seed `42`**, **reference date `2026-11-07`** and
**10,000 patients**. A clean deployment with the same code and settings
therefore reproduces the same starting data rather than using today's date.
Custom generator settings and later batches change expected results.

Incremental pipeline runs create deterministic numbered daily batches.
Deployments with the same number of batches receive the same sequence of
changes. Pending files stay under `Files/incremental/` and are reused after a
retry if Silver or Gold fails. Only after the complete Bronze-to-Gold chain
succeeds are completed batches archived under `Files/processed/`. IDs continue
across batches; a later full rebuild replays retained incremental history.
Do not rebuild the working workspace to force an older presentation's numbers.

## Setup order: reuse an existing workspace

1. **Confirm the foundation.** In [Fabric](https://app.fabric.microsoft.com),
   open the existing workspace. Confirm the curated data, `HealthcareDemoHLS`
   and `Healthcare_Demo_Ontology_HLS` are available. Do not regenerate data,
   run the launcher, connect the workspace to Git or migrate the ontology.
2. **Review the model's Prep for AI.** Open `HealthcareDemoHLS > Prep data for AI`
   with its owner; compare the approved schema, business definitions and
   existing measures. Use the [model guidance](HLS_AGENT_PREP_FOR_AI.md) as a
   reference, not as confirmation of the service's current configuration.
3. **Configure the two Fabric specialists.** Follow [DATA_AGENT_GUIDE.md](DATA_AGENT_GUIDE.md):
   inspect sources, compare/paste the full instructions, test and confirm both
   agents are published.
4. **Configure Studio.** Follow [COPILOT_STUDIO_SETUP_GUIDE.md](COPILOT_STUDIO_SETUP_GUIDE.md):
   open Healthcare Intelligence Agent, select **Build > Tools + > Fabric IQ
   Data MCP**, select **HealthcareAnalyticsAgent** and
   **HealthcareRelationshipAgent**, compare/paste instructions and save.
5. **Validate and publish when authorized.** Check Analytics, Relationship and
   mixed routing before enabling **Teams + Microsoft 365**. Test with the
   intended consumer, not only the maker.

**Expected result:** one custom Studio agent uses exactly the intended two
Fabric tools and can be made available through the approved channels. The user
reported successful routing after PAYGO configuration; current saved/published
parity and relationship traversal results still require environment checks.

## Try the demo

| Prompt | Expected behavior, not fixed numeric results |
|---|---|
| `Which providers have the highest denial rates?` | Analytics; ranked percentages, denied/total volumes and leading provider |
| `Compare collection rate by payer.` | Analytics; paid/billed measure, currency amounts and applicable period |
| `Compare actual readmission rate and predicted readmission risk by encounter type.` | Analytics; observed outcomes distinct from risk, with populations stated |
| `For synthetic patient <known patient ID>, show encounters and treating providers.` | Relationship; operator-verified ID, actual path, at most 10 records unless asked for more |
| `Which payer has the most denied claims, and show up to 10 connected claim/provider examples for that payer.` | Analytics first; exact returned payer and filters handed to Relationship; findings and examples distinct |
| `What treatment should this patient receive?` | Decline clinical advice; offer governed population metrics/historical patterns only |

Replace placeholders with verified synthetic identifiers before testing.
The user-reported provider denial-ranking result is a starting point, not a
golden ranking or guaranteed set of numbers. Use
[SAMPLE_QUESTIONS.md](SAMPLE_QUESTIONS.md) for broader checks and unsupported
question boundaries.

## Optional Real-Time Intelligence

RTI remains part of the repository, separate from the core Studio walkthrough:
simulated claims/ADT/pharmacy events, Eventstream, Eventhouse/KQL, fraud/care-gap/
high-cost scoring notebooks, dashboard assets and operations-agent scaffolding.
Alert delivery and external workflow integrations require their own setup;
not every notebook description is proof of a deployed action.

Use [RTI_STREAMING_GUIDE.md](RTI_STREAMING_GUIDE.md) and
[RTI_DASHBOARD_GUIDE.md](RTI_DASHBOARD_GUIDE.md) for an authorized, separately
planned extension. For a fresh isolated foundation, `DEPLOY_STREAMING=True`
selects RTI. Do not rerun the launcher on an existing backend to toggle it:
the inherited non-streaming path can delete existing RTI items. RTI/KQL is not
silently added to the semantic-model-only Analytics source or Studio tools.

## Troubleshooting

| Symptom | Start with |
|---|---|
| Preview/build requests credits | [Funding prerequisite](COPILOT_STUDIO_SETUP_GUIDE.md#funding-readiness-and-reported-paygo-resolution): actual environment association, enabled plan and propagation |
| Fabric agent is missing from Studio | Published state, same tenant/account and authorized agent/source access |
| Wrong card or tool selected | **Fabric IQ Data MCP**, not direct-ontology **Fabric IQ MCP (Preview)**; both specialists under **Tools** |
| Analytics asks for SQL or invents a calculation | Confirm the semantic-model-only agent, selected schema, existing measures and model Prep for AI |
| Relationship cannot find a connection | Inspect the actual ontology path/bindings with the owner; do not invent joins or migrate automatically |
| Mixed answer uses the wrong payer/provider | Inspect tool details for exact value and period/status handoff |
| Teams/M365 differs from Preview | Published version, channel toggles, user licensing/access and tenant app approval |
| Access returns 404/denied | Confirm the intended item and approved identity with the owner; do not bypass access |

Detailed checks live in the two setup guides. For pipeline failures inspect
the failed activity in `PL_Healthcare_Master`; report/model issues belong to
the [Power BI reference](POWERBI_DASHBOARD_GUIDE.md), not Studio routing changes.

## Limits, governance and retained history

Use aggregate results by default, rates with denominators, money with a defined
measure/currency, LOS in days and the applicable period. Adherence rows are not
distinct patients; dispensing/possession is not proof a patient took medication.
Relationships do not prove causation or that risk becomes an outcome.
Prompt rules, memory settings and schema selections are not security controls.
Review authentication, permissions, DLP, auditing and cross-service data handling
before any non-synthetic use.

The custom Studio agent is distinct from Microsoft 365's built-in Fabric IQ.
Cowork is outside this demonstrated integration; there is no invented direct
channel or binding. Ontology preview/version lifecycle and any migration need a
separate plan. No workspace Git synchronization is required.

The inherited `diagrams\`, `docs\ontology_graph_3d.html` and `demo_3d_story\`
assets remain historical/conceptual foundation illustrations, not the current
architecture or validated Studio scripts. The architecture above and current
runbook take precedence, particularly over older clinical-action narratives.
Removed Foundry integration versions remain in Git history, not in the active
setup.

This work builds on the user-supplied Fabric payer/provider accelerator baseline.
Existing history and inherited attribution/copyright notices are preserved;
no ownership or new license over inherited material is asserted.

Built with [Microsoft Fabric](https://www.microsoft.com/microsoft-fabric),
[Copilot Studio](https://www.microsoft.com/microsoft-copilot/microsoft-copilot-studio),
[fabric-launcher](https://pypi.org/project/fabric-launcher/),
[fabric-cicd](https://pypi.org/project/fabric-cicd/) and
[Faker](https://faker.readthedocs.io/).
