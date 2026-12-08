# Healthcare analytics with Microsoft Fabric and Copilot Studio

Explore how **synthetic claims become governed revenue-cycle evidence, a
reviewed Studio scorecard, and a Cowork payer-meeting deck**. Deploy the
foundation in your own Microsoft tenant, connect two Fabric specialists to
Copilot Studio, and complete the Revenue Cycle experience in both Studio and
Cowork.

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

A revenue-cycle leader asks **where claim denials are concentrated**, inspects
**connected synthetic claim/provider examples**, and prepares a **payer meeting**.
The semantic model supplies governed measures; the ontology supplies supported
relationships. Examples are not the aggregate denominator, denied billed dollars
are not realized losses, and people review interpretation and sharing.

**Copilot Studio and Cowork are required, not optional.** Complete the
two-specialist Studio checks, run the packaged **Revenue Cycle Briefing Agent**
to produce a reviewed **HTML scorecard**, and use **Revenue Cycle Leader in
Cowork** to produce a reviewed **six-slide payer-meeting deck**. Cowork has its
own authorized Fabric IQ/PowerPoint connection; it is not a Studio channel.
Email sending, Microsoft 365/Teams publication and streaming remain optional.
Quality and Pharmacy remain reference examples, not additional required runs.

## What is supplied

| Asset | What you do with it |
|---|---|
| Synthetic generator, four lakehouses, ETL notebooks and pipelines | Deploy once; follow CSV -> Bronze -> Silver Stage -> Silver ODS -> Gold |
| `HealthcareDemoHLS` semantic model and existing measures | Inspect bindings, grain and definitions; manually save Prep for AI |
| Ontology definitions and graph helpers | Verify current-tenant compatibility, source bindings and an actual path |
| Inherited foundation agents | Check deployment; these are not the two specialists you create |
| Specialist and Studio instructions | Manually configure, test and publish Analytics and Relationship; test Studio routing |
| Revenue Cycle Studio solution and Cowork plugin | Required: configure both experiences and review the scorecard and payer-meeting deck |
| Quality/Pharmacy examples and RTI assets | Reference personas and separate extensions, each with its own readiness checks |

No access to the original private repository, GitHub token, local Python,
repository clone or Power BI Desktop is needed for the customer launcher route.
Fabric, Studio and Cowork still require their own organizational sign-in,
permissions, licenses, feature enablement and funding.

## Quick Start

1. **Check readiness and costs.** Use [Module 0](lab-guide/00-prerequisites.md).
   Arrange approved Fabric capacity, a disposable workspace, Studio solution
   import/file tools, and Cowork Fabric IQ/PowerPoint access and funding.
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
5. **Explore, prepare and connect.** Complete Modules 2-6 and 8 below, including
   the Revenue Cycle Studio HTML scorecard and Cowork six-slide deck.
   Reconcile both with actual evidence, then [clean up](lab-guide/09-cleanup.md).

The launcher is for fresh deployments, not incremental onboarding or recovery.
It installs a package before preflight, then resolves the source to one commit
and checks the complete target inventory before deploying Fabric items.

## Follow the demo

### Required builder path

| Stage | Guide | Completion evidence |
|---|---|---|
| **0** | [Prerequisites, permissions and costs](lab-guide/00-prerequisites.md) | Approved Fabric, Studio package/file tools, Cowork/PowerPoint, funding and spending owner |
| **1** | [Deploy and verify Fabric](lab-guide/01-deploy-fabric.md) | Confirmed required-stage results, not just a final message |
| **2** | [Explore notebooks and data](lab-guide/02-explore-the-data-foundation.md) | Explain one record's flow and the Gold fact/dimension grain |
| **3** | [Inspect the model and prepare it for AI](lab-guide/03-prepare-semantic-model-for-ai.md) | Trusted baseline and saved AI schema/instructions |
| **4** | [Inspect ontology and relationships](lab-guide/04-ontology-and-relationships.md) | Actual source bindings and a supported synthetic patient path |
| **5** | [Create, test and publish both specialists](lab-guide/05-configure-the-two-data-agents.md) | Analytics model-only and Relationship ontology-only pass tests |
| **6** | [Connect Studio and run Revenue Cycle](lab-guide/06-connect-copilot-studio.md) | Three orchestrator routes checked; Revenue Cycle Briefing Agent produces a reviewed HTML scorecard |
| **8** | [Complete Revenue Cycle in Cowork](lab-guide/08-cowork-and-outcomes.md) | Separate Fabric IQ/PowerPoint tools tested; reviewed six-slide payer-meeting deck |
| **Finish** | [Cleanup or deliberate retention](lab-guide/09-cleanup.md) | Owned workloads/resources and remaining billing exposure accounted for |

Module 7 is optional channel publication; continue directly from Module 6 to
Module 8 for the required journey. Importing the Studio bundle includes other
personas, but only Revenue Cycle must be exercised.

### References and optional extensions

Each has additional permissions, policies, costs, tests and cleanup. None is
proof that another route works.

| Extension | Start here |
|---|---|
| Quality or Pharmacy Studio agents and reports | [Solution reference](solutions/FabricMCSDemos/README.md); Revenue Cycle is already required above |
| Email a generated report | Same solution guide; opt-in Outlook action, review and explicit confirmation |
| Publish to Microsoft 365 Copilot / Teams | [Module 7](lab-guide/07-publish-to-microsoft-365-copilot.md); consumer licensing, app approval and user tests |
| Report authoring | [Power BI exercise](docs/optional/POWERBI_DASHBOARD_GUIDE.md) |
| Incremental data | [Lifecycle and retry boundaries](docs/reference/DATA_LIFECYCLE.md); changes the starting fixture |
| Streaming and operational dashboards | [RTI streaming](docs/optional/RTI_STREAMING_GUIDE.md) and [RTI dashboard](docs/optional/RTI_DASHBOARD_GUIDE.md); dedicated extension validation |

## Architecture

[![Required Revenue Cycle journey: Fabric evidence, two-specialist Studio, Revenue Cycle HTML scorecard and Cowork payer-meeting deck through a separate connection](docs/images/architecture/healthcare-learning-path.svg)](https://maithreyinarayanan.github.io/Fabric-Healthcare-Copilot-Studio-Demo/)

**[Explore the interactive Revenue Cycle journey](https://maithreyinarayanan.github.io/Fabric-Healthcare-Copilot-Studio-Demo/)**:
select a stage for prompts, setup links and completion evidence. The hosted
page becomes available after the Pages workflow deploys these changes from
`main`. Before then, download the repository ZIP and open `site/index.html`
with its adjacent assets intact; GitHub's HTML file view shows source.

The diagram is an **architecture illustration, not deployment evidence**.
GitHub provides code anonymously. Fabric authenticates the builder and source
queries. Studio authenticates its tools separately; publishing does not grant
data permissions. Cowork has its own authorized connection.

## Present the demo

Use the [Revenue Cycle builder runbook](docs/scenarios/REVENUE_CYCLE_BUILDER_RUNBOOK.md)
to show question -> governed measure -> connected example -> Studio scorecard
-> Cowork payer-meeting deck. The [two-specialist runbook](docs/scenarios/TWO_SPECIALIST_DEMO_RUNBOOK.md)
provides additional routing prompts; the [Quality runbook](docs/scenarios/QUALITY_BUILDER_RUNBOOK.md)
remains a reference. Rehearse with your actual results; do not assume a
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
