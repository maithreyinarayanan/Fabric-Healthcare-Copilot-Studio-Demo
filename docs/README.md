# Reference library and repository map

**Looking for the walkthrough?** Use the [learning path](../README.md#follow-the-demo).
This page is for extra examples, administrator procedures, technical assets,
and credits. You do not need to read every reference to complete the demo.

## Required Revenue Cycle experiences and reference personas

| Experience | Guide |
|---|---|
| Required Revenue Cycle Studio agent; Quality and Pharmacy references | [Solution onboarding, screenshots, and packages](../solutions/FabricMCSDemos/README.md) |
| Required Revenue Cycle Cowork plugin and separate Fabric IQ/PowerPoint connection | [Leadership role plugins and walkthroughs](../cowork/README.md) |

**Studio and Cowork are both required.** Complete Modules 0-6 and 8, including
the Revenue Cycle HTML scorecard and six-slide payer-meeting deck. The bundle
includes Quality and Pharmacy; those personas remain references, not required
runs. Module 7 channel publication and actual email sending remain optional.

For the required route, start with the [builder learning path](../README.md#follow-the-demo).
See [validation/release status](reference/VALIDATION.md),
[layer-specific troubleshooting](reference/TROUBLESHOOTING.md),
[cleanup](../lab-guide/09-cleanup.md) and the
[Revenue Cycle presentation runbook](scenarios/REVENUE_CYCLE_BUILDER_RUNBOOK.md).

## Detailed Fabric and setup references

| Need | Reference |
|---|---|
| New-workspace deployment, configuration, and fixture checks | [Fabric Quick Start](../lab-guide/01-deploy-fabric.md) |
| Required model inspection, AI schema, and model instructions | [Model readiness and Prep for AI](../lab-guide/03-prepare-semantic-model-for-ai.md) |
| Optional full report authoring and DAX examples | [Power BI authoring exercise](optional/POWERBI_DASHBOARD_GUIDE.md) |
| Combined foundation HLS agent: SQL/DAX sources, schemas, few-shots, customization | [HealthcareHLSAgent guide](reference/HEALTHCARE_HLS_AGENT_GUIDE.md) |
| Foundation HLS/graph instructions and ontology inventory | [Fabric agent instructions](reference/FABRIC_AGENT_INSTRUCTIONS.md) |
| Current two-specialist source inventory and complete prompts | [DATA_AGENT_GUIDE.md](reference/DATA_AGENT_GUIDE.md) |
| Full two-tool Studio setup and orchestration | [COPILOT_STUDIO_SETUP_GUIDE.md](reference/COPILOT_STUDIO_SETUP_GUIDE.md) |
| Model-owner AI schema and instructions, including curated Analytics additions | [HLS_AGENT_PREP_FOR_AI.md](reference/HLS_AGENT_PREP_FOR_AI.md) |
| Administrator environment setup and funding | [Environment readiness](reference/ENVIRONMENT_READINESS.md) |
| Deterministic batches, retries, and deployment cautions | [Data lifecycle](reference/DATA_LIFECYCLE.md) |

## Scenarios and separate extensions

| Need | Guide |
|---|---|
| Present a Fabric patient investigation | [Fabric executive runbook](scenarios/EXECUTIVE_DEMO_RUNBOOK.md) |
| Present the two-specialist Studio experience | [Studio runbook](scenarios/TWO_SPECIALIST_DEMO_RUNBOOK.md) |
| Present the required Revenue Cycle journey | [Scorecard and payer-meeting deck runbook](scenarios/REVENUE_CYCLE_BUILDER_RUNBOOK.md) |
| Explore a Quality reference scenario | [Quality briefing runbook](scenarios/QUALITY_BUILDER_RUNBOOK.md) |
| Explore the source HLS and graph agents | [Fabric question library](scenarios/SAMPLE_QUESTIONS.md) |
| Test specialist routing and unsupported-question boundaries | [Specialist questions](scenarios/TWO_SPECIALIST_QUESTIONS.md) |
| Explain business value and scenario limits | [Provider use cases](scenarios/PROVIDER_USE_CASES.md), [readmission workflow](scenarios/POST_DISCHARGE_READMISSION_PREVENTION.md) |
| Add Real-Time Intelligence separately | [Streaming](optional/RTI_STREAMING_GUIDE.md), [dashboard](optional/RTI_DASHBOARD_GUIDE.md) |
| Finish the Cowork story and review the final artifact | [Cowork, Fabric IQ, and outcomes](../lab-guide/08-cowork-and-outcomes.md) |

## Technical asset locations

| Location | Purpose |
|---|---|
| [`Healthcare_Launcher.ipynb`](../Healthcare_Launcher.ipynb), [`deployment.yaml`](../deployment.yaml) | Customer launcher; YAML is advanced artifact configuration, not equivalent end-to-end deployment |
| [`workspace`](../workspace) | Fabric notebooks, pipelines, lakehouses, semantic model, reports, and inherited agents |
| [`ontology`](../ontology), [`data_agents`](../data_agents) | Foundation ontology/agent definitions consumed by deployment helpers |
| [`scripts`](../scripts), [`maintenance`](../scripts/maintenance) | Deployment helpers and less frequently used diagnostic/export tools |
| [`healthcare_knowledge`](../healthcare_knowledge) | Synthetic reference documents; uploading does not configure knowledge retrieval |
| [`solutions`](../solutions), [`cowork`](../cowork) | Core Studio and Cowork experiences |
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
includes an attributed **Microsoft Learn import screenshot**. The README also
links the existing **Quality Agent report examples**. Module 3 adds an attributed
**Prep data for AI** reference screenshot. Original agent-source selection,
Studio, and Cowork screenshots remain with their corresponding setup steps.

The following **project-specific setup captures are still missing**. Capture
them from a clean synthetic-data demo, after the corresponding checks pass;
do not substitute mock UI or use a generated image as deployment evidence.

| Capture to add | Place it beside | What it should make clear |
|---|---|---|
| **Workspace capacity assignment** | Prerequisites, Fabric access | Correct workspace type and active approved capacity; no suggestion that F64 is universally required |
| **Launcher CONFIGURATION cell** | Quick Start, configuration review | Repository/branch and core flags before **Run all**, with no token visible |
| **Saved HealthcareDemoHLS AI schema/instructions** | Model readiness walkthrough | The actual approved healthcare selections and saved model guidance, not the generic reference screenshot |
| **Successful full-load run and activity details** | Quick Start, verification | The real Cell 7 pipeline succeeded, not just a final printed message |
| **Populated Gold tables and deployed items** | Data foundation walkthrough | Where the four lakehouses, model, report, and agents appear after setup |
| **Graph traversal and Studio tool calls** | Modules 4-6 and Quality runbook | Required path, exact entity/filter handoff and a human-reviewed briefing |

Crop to the relevant controls. **Redact tenant/account details, workspace IDs,
subscription/billing identifiers, and any credentials**; use only synthetic
records. Label UI-version differences and distinguish expected examples from
the evidence of a particular run.

## Sources and adaptations

The modular navigation is inspired by
[nairsanjeev/FabricHackathon](https://github.com/nairsanjeev/FabricHackathon).

The primary Fabric content source is
[rasgiza/Fabric-Payer-Provider-HealthCare-Demo at `0b330d3`](https://github.com/rasgiza/Fabric-Payer-Provider-HealthCare-Demo/tree/0b330d3ef48cca66c8741757e783cb2c2cd2ed04).
The detailed Power BI, streaming, dashboard, foundation-agent, use-case, question,
and scenario pages retain that content and section structure rather than
replacing them with short summaries.

Adaptations remove the excluded orchestration integration, fix relative links,
use this repository's configuration, distinguish the source combined HLS agent
from the current two specialists, and qualify source fixture/clinical/ROI claims.
The current upstream optional follow-up-table and side-by-side new-ontology
launcher steps are not copied as runnable instructions: this checkout does not
implement those launcher options. No runtime feature port or ontology migration
is implied.

Rafael's curated experience content comes from
[this repository at `fa5e413`](https://github.com/mnarayanan_microsoft/Fabric-Healthcare-Copilot-Studio-Demo/tree/fa5e413349e7aa17cf1d770de69a975b67f91633):
`cowork`, `solutions/FabricMCSDemos`, and their screenshots are preserved.
The specialist and Prep for AI configuration linked by those pages is retained.
The Fabric agent-setup screenshots already match the upstream source and are
used in the manual specialist-creation walkthrough, after ontology inspection.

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
