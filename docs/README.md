# Reference library and repository map

**Looking for the walkthrough?** Start with [Getting started](../GETTING_STARTED.md).
This page is for extra examples, administrator procedures, technical assets,
and credits. You do not need to read every reference to complete the demo.

## Walkthroughs and examples

- **Cowork:** [original role plugins, prompts and walkthrough](../cowork/README.md).
  Module 7 links directly to the Revenue Cycle workflow.
- **Packaged Studio examples:** [original onboarding, screenshots and packages](../solutions/FabricMCSDemos/README.md).
  Explore these separately from the required Healthcare agent setup.

The modular guides link to the complete setup instructions, prompts and
packages at the relevant step.

For the shared learning path, use [Getting started](../GETTING_STARTED.md).
For presentation prompts, use the
[Revenue Cycle runbook](scenarios/REVENUE_CYCLE_BUILDER_RUNBOOK.md).
Maintainers can use the [release checklist](reference/VALIDATION.md).

## Detailed Fabric and setup references

| Need | Reference |
|---|---|
| New-workspace deployment, configuration, and fixture checks | [Fabric Quick Start](../lab-guide/01-deploy-fabric.md) |
| Required source checks, AI schema, and model instructions; optional model tour | [Model readiness and Prep for AI](../lab-guide/03-prepare-semantic-model-for-ai.md) |
| Optional full report authoring and DAX examples | [Power BI authoring exercise](optional/POWERBI_DASHBOARD_GUIDE.md) |
| Combined foundation HLS agent: SQL/DAX sources, schemas, few-shots, customization | [HealthcareHLSAgent guide](reference/HEALTHCARE_HLS_AGENT_GUIDE.md) |
| Foundation HLS/graph instructions and ontology inventory | [Fabric agent instructions](reference/FABRIC_AGENT_INSTRUCTIONS.md) |
| Current two-data-agent source inventory and complete prompts | [DATA_AGENT_GUIDE.md](reference/DATA_AGENT_GUIDE.md) |
| Full two-tool Studio setup and orchestration | [COPILOT_STUDIO_SETUP_GUIDE.md](reference/COPILOT_STUDIO_SETUP_GUIDE.md) |
| Model-owner AI schema and instructions, including curated Analytics additions | [HLS_AGENT_PREP_FOR_AI.md](reference/HLS_AGENT_PREP_FOR_AI.md) |
| Administrator environment setup and funding | [Environment readiness](reference/ENVIRONMENT_READINESS.md) |
| Deterministic batches, retries, and deployment cautions | [Data lifecycle](reference/DATA_LIFECYCLE.md) |

## Scenarios and separate extensions

| Need | Guide |
|---|---|
| Present a Fabric patient investigation | [Fabric executive runbook](scenarios/EXECUTIVE_DEMO_RUNBOOK.md) |
| Present the Healthcare agent using two Fabric data agents | [Studio runbook](scenarios/TWO_SPECIALIST_DEMO_RUNBOOK.md) |
| Present the required Revenue Cycle journey | [Healthcare briefing and payer-meeting deck runbook](scenarios/REVENUE_CYCLE_BUILDER_RUNBOOK.md) |
| Explore a Quality reference scenario | [Quality briefing runbook](scenarios/QUALITY_BUILDER_RUNBOOK.md) |
| Explore the source HLS and graph agents | [Fabric question library](scenarios/SAMPLE_QUESTIONS.md) |
| Test data-agent routing and unsupported-question boundaries | [Data-agent questions](scenarios/TWO_SPECIALIST_QUESTIONS.md) |
| Explain business value and scenario limits | [Provider use cases](scenarios/PROVIDER_USE_CASES.md), [readmission workflow](scenarios/POST_DISCHARGE_READMISSION_PREVENTION.md) |
| Add Real-Time Intelligence separately | [Streaming](optional/RTI_STREAMING_GUIDE.md), [dashboard](optional/RTI_DASHBOARD_GUIDE.md) |
| Finish the Cowork story and review the final artifact | [Cowork, Fabric IQ, and outcomes](../lab-guide/07-cowork-and-outcomes.md) |
| Optional publication, not Cowork setup | [Studio channels versus direct Fabric publishing](optional/PUBLISH_TO_MICROSOFT_365.md) |

## Technical asset locations

| Location | Purpose |
|---|---|
| [`Healthcare_Launcher.ipynb`](../Healthcare_Launcher.ipynb), [`deployment.yaml`](../deployment.yaml) | Customer launcher; YAML is advanced artifact configuration, not equivalent end-to-end deployment |
| [`workspace`](../workspace) | Fabric notebooks, pipelines, lakehouses, semantic model, reports, and inherited agents |
| [`ontology`](../ontology), [`data_agents`](../data_agents) | Foundation ontology/agent definitions consumed by deployment helpers |
| [`scripts`](../scripts), [`maintenance`](../scripts/maintenance) | Deployment helpers and less frequently used diagnostic/export tools |
| [`healthcare_knowledge`](../healthcare_knowledge) | Synthetic reference documents; uploading does not configure knowledge retrieval |
| [`solutions`](../solutions), [`cowork`](../cowork) | Packaged Studio reference examples and the Cowork walkthrough/plugins |
| [`images`](images), [`architecture`](images/architecture) | Screenshots, the current architecture image, and its editable source |
| [`rti_dashboard`](../rti_dashboard) | Separate RTI dashboard definition |
| [`archive`](archive/README.md) | Historical story pages retained for owner review |

Deployment-sensitive paths remain stable. You do not need to browse these
implementation folders to follow the lab. Older architecture illustrations
are retained under `images/architecture/reference`; they may include components
outside the current demo.

The [interactive Revenue Cycle journey](https://maithreyinarayanan.github.io/Fabric-Healthcare-Copilot-Studio-Demo/)
is published by GitHub Pages after merge to `main`. For local use, download the
repository and open `site/index.html` with its neighboring files. Publication
setup is documented in [site/README.md](../site/README.md).
The matching static diagram is available as an
[SVG image](images/architecture/healthcare-learning-path.svg) and an
[editable Excalidraw source](images/architecture/healthcare-learning-path.excalidraw).

## Setup screenshot coverage

The [Fabric Quick Start](../lab-guide/01-deploy-fabric.md#1-import-the-raw-notebook)
includes an attributed **Microsoft Learn import screenshot**. Module 3 has an
attributed **Prep data for AI** reference screenshot.

- **Module 5:** real captures sit beside the Analytics instruction editor,
  Relationship source/instructions, Analytics test and publication steps.
  The ontology source-picker example is available beside source selection.
- **Module 6:** the tool picker and two-agent Tools panel sit beside the
  Fabric IQ Data MCP connection steps.
- **Additional walkthroughs:** original Studio, Cowork and report screenshots
  remain unchanged beside their instructions.

For remaining coverage, capture the following from a clean
synthetic-data demo in priority order. Use actual tenant controls and describe
UI-version differences in the caption; do not substitute mock UI.

| Priority / capture | Exact placement | What to select and show |
|---|---|---|
| **P1 - approved capacity and empty target** | [Module 0, Section 1](../lab-guide/00-prerequisites.md#1-confirm-access) | Workspace **Settings > Workspace type** with the approved capacity assignment; a second workspace-list view showing only the imported launcher before deployment |
| **P2 - launcher configuration** | [Module 1, Section 2](../lab-guide/01-deploy-fabric.md#2-review-configuration-and-authorize-the-target) | Open **CONFIGURATION - Your workspace**: show the workspace-ID field and confirmation flag; redact the target ID. Source and deployment options stay preset |
| **P3 - successful pipeline and Gold** | [Module 1, Section 4](../lab-guide/01-deploy-fabric.md#4-verify-the-foundation) and [Module 2, Section 3](../lab-guide/02-explore-the-data-foundation.md#3-follow-a-pipeline-run) | Select the actual Cell 7-triggered **PL_Healthcare_Master** run, **Check_Load_Mode > Execute_Full_Load**, then child **PL_Healthcare_Full_Load** activities. Also show **lh_gold_curated > Tables** and small synthetic previews of `dim_patient`, `fact_encounter`, `fact_claim` |
| **P4 - saved healthcare AI preparation** | [Module 3, Sections 2-3](../lab-guide/03-prepare-semantic-model-for-ai.md#2-configure-the-ai-data-schema) | **HealthcareDemoHLS > Prep data for AI > Simplify the data schema** after saving/reopening; show actual selected healthcare tables/fields and the saved **AI instructions**. Capture both panes, not generic product examples |
| **P5 - ontology bindings and path** | [Module 4, Sections 1-2](../lab-guide/04-ontology-and-relationships.md#1-find-the-ontology) | Open **Healthcare_Demo_Ontology_HLS**, its actual source bindings, then a successful supported Patient/Encounter/Provider traversal. Keep only minimal synthetic IDs; redact workspace/source identifiers |
| **P6 - complete source scope and Studio routes** | [Module 5](../lab-guide/05-configure-the-two-data-agents.md) and [Module 6, Section 4](../lab-guide/06-connect-copilot-studio.md#4-test-three-routes) | Supplement the existing captures with the saved 12-table Analytics scope and published test state. Capture Preview traces for analytics, relationship and a mixed question, showing Analytics first and the exact payer/filter handoff |
| **P7 - reviewed briefing and deck** | [Module 6, Section 5](../lab-guide/06-connect-copilot-studio.md#5-produce-and-review-the-briefing) and [Module 7, Section 3](../lab-guide/07-cowork-and-outcomes.md#3-review-the-deck) | Show the Healthcare Intelligence Agent's reviewed Revenue Cycle in-chat briefing and tool evidence; show the actual Cowork PowerPoint's **six-slide** thumbnail view and one readable evidence slide. Reconcile payer/period/figures before capture |

Crop to the relevant controls. **Redact tenant/account details, workspace IDs,
subscription/billing identifiers, and any credentials**; use only synthetic
records. Label UI-version differences and distinguish expected examples from
the evidence of a particular run.

Use the [walkthrough review checklist](reference/VALIDATION.md) when preparing
an update. Add images only after captures are available; keep existing
screenshots in the original walkthroughs unchanged.

## Sources and adaptations

The modular navigation is inspired by
[nairsanjeev/FabricHackathon](https://github.com/nairsanjeev/FabricHackathon).
The concise entry point and progressive-disclosure approach also take design
inspiration from [jbarry15/fabric-architecture-companion-public](https://github.com/jbarry15/fabric-architecture-companion-public);
its runtime/tooling is not part of this lab.

The primary Fabric content source is
[rasgiza/Fabric-Payer-Provider-HealthCare-Demo at `0b330d3`](https://github.com/rasgiza/Fabric-Payer-Provider-HealthCare-Demo/tree/0b330d3ef48cca66c8741757e783cb2c2cd2ed04).
The detailed Power BI, streaming, dashboard, foundation-agent, use-case, question,
and scenario pages retain that content and section structure rather than
replacing them with short summaries.

Adaptations remove the excluded orchestration integration, fix relative links,
use this repository's configuration, distinguish the source combined HLS agent
from the current two data agents, and qualify source fixture/clinical/ROI claims.
The current upstream optional follow-up-table and side-by-side new-ontology
launcher steps are not copied as runnable instructions: this checkout does not
implement those launcher options. No runtime feature port or ontology migration
is implied.

The curated experience content comes from
[this repository at `fa5e413`](https://github.com/maithreyinarayanan/Fabric-Healthcare-Copilot-Studio-Demo/tree/fa5e413349e7aa17cf1d770de69a975b67f91633):
`cowork`, `solutions/FabricMCSDemos`, and their screenshots are preserved.
The data-agent and Prep for AI configuration linked by those pages is retained.
The Fabric agent-setup screenshots already match the upstream source and are
used in the manual data-agent creation walkthrough, after ontology inspection.
The additional setup captures supplied for this lab are cropped to relevant
controls; their figures illustrate a particular run rather than expected results.

The optional
[Semantic Model AI Readiness Assessment](https://github.com/justinbarry_microsoft/fabric-semantic-model-ai-readiness/tree/3e6342a28642e5e92aa325274108fa78a8f9016a)
was reviewed as an independent, read-only assessment reference. Its
structure/business-meaning/AI-preparation review is useful context, not a
required installation, a Microsoft certification, or proof of answer accuracy.
Product guidance and runtime checks remain authoritative.

Root guides moved in this organization:

| Former root guide | Current location |
|---|---|
| `POWERBI_DASHBOARD_GUIDE.md` | `docs/optional/POWERBI_DASHBOARD_GUIDE.md` |
| `DATA_AGENT_INSTRUCTIONS.md` | `docs/reference/FABRIC_AGENT_INSTRUCTIONS.md` |
| `LEGACY_HLS_DATA_AGENT_GUIDE.md` | `docs/reference/HEALTHCARE_HLS_AGENT_GUIDE.md` |
| `EXECUTIVE_DEMO_RUNBOOK.md`, `SAMPLE_QUESTIONS.md`, `PROVIDER_USE_CASES.md`, `POST_DISCHARGE_READMISSION_PREVENTION.md` | `docs/scenarios` |
| `RTI_STREAMING_GUIDE.md`, `RTI_DASHBOARD_GUIDE.md` | `docs/optional` |
| `DATA_AGENT_GUIDE.md`, `COPILOT_STUDIO_SETUP_GUIDE.md`, `HLS_AGENT_PREP_FOR_AI.md` | `docs/reference` |
