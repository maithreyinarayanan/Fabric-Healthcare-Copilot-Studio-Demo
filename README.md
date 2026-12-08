# Healthcare analytics with Microsoft Fabric and Copilot Studio

Explore how **synthetic healthcare data becomes governed measures, connected
examples, and a human-reviewed leadership briefing**. Deploy the foundation in
your own Microsoft tenant, inspect its notebooks and data, and connect two Fabric
specialists to Copilot Studio.

> [!IMPORTANT]
> **Deployment candidate, not yet end-to-end verified in Fabric.** Repository
> checks do not establish tenant access, ontology compatibility or answer
> accuracy. See [validation status and acceptance gates](docs/reference/VALIDATION.md).
> Customer release also requires the repository owner's redistribution/license
> review; public visibility alone is not a license grant.

> [!WARNING]
> **Synthetic data only. Learning/demo use, not production or clinical use.**
> Use a dedicated approved **empty workspace**, never a shared or working backend.
> If a foundation already exists, [explore it read-only](lab-guide/02-explore-the-data-foundation.md);
> do not run the launcher against it.

## The story you'll follow

A quality leader asks **where observed readmissions are concentrated**, inspects
**connected synthetic encounters and providers**, and prepares a **quality-meeting
brief**. The semantic model supplies measures; the ontology supplies supported
relationships. Examples do not establish a metric's denominator or a clinical
cause. A person reviews the evidence and decides what to investigate.

Your required endpoint is **a reviewed briefing in Studio Preview**. You do not
need to publish a channel, import a solution, send email, create reports, enable
Cowork, or run streaming to complete it.

## What is supplied

| Asset | What you do with it |
|---|---|
| Synthetic generator, four lakehouses, ETL notebooks and pipelines | Deploy once; follow CSV -> Bronze -> Silver Stage -> Silver ODS -> Gold |
| `HealthcareDemoHLS` semantic model and existing measures | Inspect bindings, grain and definitions; manually save Prep for AI |
| Ontology definitions and graph helpers | Verify current-tenant compatibility, source bindings and an actual path |
| Inherited foundation agents | Check deployment; these are not the two specialists you create |
| Specialist and Studio instructions | Manually configure, test and publish Analytics and Relationship; test Studio routing |
| Optional packages, reports, plugins and RTI assets | Follow an extension only after its separate readiness and cost checks |

No access to the original private repository, GitHub token, local Python,
repository clone or Power BI Desktop is needed for the customer launcher route.
Fabric and Studio still require their own organizational sign-in, permissions,
licenses, feature enablement and funding.

## Quick Start

1. **Check readiness and costs.** Use [Module 0](lab-guide/00-prerequisites.md).
   Arrange approved Fabric capacity, a disposable workspace and later Studio
   access/funding with your own administrators.
2. **Download one notebook:** [`Healthcare_Launcher.ipynb`](Healthcare_Launcher.ipynb).
   Use **Download raw file**, then import it into the approved empty Fabric
   workspace. Do not import every notebook.
3. **Review before running.** Follow [Module 1](lab-guide/01-deploy-fabric.md).
   Confirm this public repository and reviewed published ref, set
   `EXPECTED_WORKSPACE_ID`, and set `CONFIRM_NEW_WORKSPACE=True` only after
   reviewing target and costs. Leave `GITHUB_TOKEN` empty and optional flags off.
4. **Verify actual results.** Inspect the pipeline activities, populated Gold
   tables, model refresh and ontology/graph query results. The default initial
   fixture has **10,000 patients**; compare at the documented grain.
5. **Explore, prepare and connect.** Complete Modules 2-6 below, ending with
   a reviewed in-chat briefing. [Clean up](lab-guide/09-cleanup.md) when finished.

The launcher is for fresh deployments, not incremental onboarding or recovery.
It installs a package before preflight, then resolves the source to one commit
and checks the complete target inventory before deploying Fabric items.

## Follow the demo

### Required builder path

| Stage | Guide | Completion evidence |
|---|---|---|
| **0** | [Prerequisites, permissions and costs](lab-guide/00-prerequisites.md) | Approved tenant, capacity, roles, Studio funding and spending owner |
| **1** | [Deploy and verify Fabric](lab-guide/01-deploy-fabric.md) | Confirmed required-stage results, not just a final message |
| **2** | [Explore notebooks and data](lab-guide/02-explore-the-data-foundation.md) | Explain one record's flow and the Gold fact/dimension grain |
| **3** | [Inspect the model and prepare it for AI](lab-guide/03-prepare-semantic-model-for-ai.md) | Trusted baseline and saved AI schema/instructions |
| **4** | [Inspect ontology and relationships](lab-guide/04-ontology-and-relationships.md) | Actual source bindings and a supported synthetic patient path |
| **5** | [Create, test and publish both specialists](lab-guide/05-configure-the-two-data-agents.md) | Analytics model-only and Relationship ontology-only pass tests |
| **6** | [Connect Studio and review a briefing](lab-guide/06-connect-copilot-studio.md) | Three routes checked in Preview and evidence reconciled by a human |
| **Finish** | [Cleanup or deliberate retention](lab-guide/09-cleanup.md) | Owned workloads/resources and remaining billing exposure accounted for |

### Optional extensions

Each has additional permissions, policies, costs, tests and cleanup. None is
proof that another route works.

| Extension | Start here |
|---|---|
| Packaged Revenue Cycle, Quality or Pharmacy agents and HTML reports | [Solution onboarding](solutions/FabricMCSDemos/README.md); Analytics-only, separate solution-import/file-tool prerequisites |
| Email a generated report | Same solution guide; opt-in Outlook action, review and explicit confirmation |
| Publish to Microsoft 365 Copilot / Teams | [Module 7](lab-guide/07-publish-to-microsoft-365-copilot.md); consumer licensing, app approval and user tests |
| Cowork leadership artifacts | [Module 8](lab-guide/08-cowork-and-outcomes.md); separate Fabric IQ/Office connection and funding |
| Report authoring | [Power BI exercise](docs/optional/POWERBI_DASHBOARD_GUIDE.md) |
| Incremental data | [Lifecycle and retry boundaries](docs/reference/DATA_LIFECYCLE.md); changes the starting fixture |
| Streaming and operational dashboards | [RTI streaming](docs/optional/RTI_STREAMING_GUIDE.md) and [RTI dashboard](docs/optional/RTI_DASHBOARD_GUIDE.md); dedicated extension validation |

## Architecture

![Required route from synthetic data through prepared sources and specialists to a reviewed Studio Preview briefing, with optional experiences on separate branches](docs/images/architecture/healthcare-learning-path.svg)

The diagram is an **architecture illustration, not deployment evidence**.
GitHub provides code anonymously. Fabric authenticates the builder and source
queries. Studio authenticates its tools separately; publishing does not grant
data permissions. Cowork has its own authorized connection.

## Present the demo

Use the [Quality briefing runbook](docs/scenarios/QUALITY_BUILDER_RUNBOOK.md)
to show question -> measure -> connected example -> reviewed briefing.
The [two-specialist runbook](docs/scenarios/TWO_SPECIALIST_DEMO_RUNBOOK.md)
adds revenue-cycle prompts. Rehearse with your actual results; do not assume a
historic patient ID, winning payer or sample-report number is present.

Reference screenshots and [curated report examples](solutions/FabricMCSDemos/README.md)
show intended experiences, not proof of your setup. Actual validated setup
captures are still pending. Never substitute mock UI for execution evidence.

## Troubleshooting and references

Start with the **first failed operation** in
[troubleshooting](docs/reference/TROUBLESHOOTING.md). Distinguish a GitHub download
404 from a Fabric token/permission error or a Studio funding/policy problem.
Do not paste tokens, grant broad access or disable safeguards to get past one.

[Validation and release status](docs/reference/VALIDATION.md) records what is
checked and what still needs an operator-run workspace test.
[Repository map and sources](docs/README.md) locates implementation assets and
preserves attribution. Author-only diagnostics are not setup prerequisites.

## Scope

All data is synthetic. Recorded readmission flags are not a validated
eligible-index 30-day measure; medication possession does not prove ingestion;
predictions are not outcomes. This repository does not establish a clinical,
PHI, regulatory compliance, production security or operational readiness posture.
No diagnosis, treatment, automated clinical action or prevented-outcome claim
is supported. People remain responsible for access, interpretation and sharing.
