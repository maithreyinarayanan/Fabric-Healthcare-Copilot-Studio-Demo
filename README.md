# Healthcare analytics with Fabric, Copilot Studio, and Cowork

A deployable Microsoft Fabric healthcare foundation, extended with Copilot
Studio agents, Microsoft 365 Copilot, and Cowork leadership experiences.

The accelerator uses synthetic clinical, claims, pharmacy, provider, payer,
quality, and social determinants of health (SDOH) data to demonstrate how a
shared healthcare data foundation supports reporting, natural-language
analytics, operational alerts, and AI-assisted investigation.

> [!IMPORTANT]
> **New to this demo?** Start with [prerequisites and licensing](lab-guide/00-prerequisites.md).
> **Already have the Fabric foundation?** [Inspect the existing data](lab-guide/02-explore-the-data-foundation.md)
> instead. **Do not run the deployment launcher against a working workspace.**

## The story you'll follow

A quality leader needs to understand **where observed readmissions are
concentrated**, inspect **related patient records**, and prepare a
**quality-meeting brief**. The same foundation also supports the Revenue Cycle
and Pharmacy leadership experiences.

**Prepare the model for AI. Measure in Fabric. Investigate relationships. Bring the evidence into Copilot.
Prepare a reviewed leadership output.** You will follow that progression from
synthetic data and a shared semantic model to Studio and Cowork. Related records
illustrate a metric; they do not establish its denominator or a clinical cause.

<details>
<summary><strong>See an example of the final Quality Agent report</strong></summary>

<img src="docs/images/copilot-studio-solutions/quality-report.png" alt="Curated Quality Agent report showing observed readmissions, reporting scope, evidence limits, and questions for review" width="640">

This existing curated example shows the leadership output, **not** the Fabric
deployment dashboard or proof that your own setup has completed.

</details>

## What you get

<details>
<summary><strong>Explore the supplied assets and experiences</strong></summary>

| Capability | What it provides |
|---|---|
| Medallion data foundation | Bronze, Silver, and Gold healthcare lakehouses |
| Data engineering | Sample-data generation, transformation notebooks, and pipelines |
| Healthcare semantic model | Prebuilt dimensions, facts, measures, and Direct Lake binding; inspect and manually prepare its AI schema/instructions |
| Power BI dashboard | Prebuilt executive, revenue-cycle, quality, cost, member, and provider views; report authoring is optional |
| Fabric foundation agents | Combined HLS analytics and ontology investigation |
| Two specialist data agents | Governed model analytics and bounded relationship traversal for the Studio demo |
| Copilot Studio and Microsoft 365 Copilot | A two-tool Healthcare Intelligence Agent, plus curated Revenue Cycle, Quality, and Pharmacy agents |
| Cowork and Fabric IQ plugin | Curated leadership skills that turn Fabric results into reviewed Office artifacts |
| Real-Time Intelligence — **optional** | Separate streaming, KQL, alerts, operations-agent, and dashboard extension |

</details>

**Already supplied:** the Fabric model definition, measures, ontology definitions,
and deployment helpers. **Required manual work:** model Prep for AI, source
inspection, our two specialists, Studio integration, publishing, and Cowork setup.
**Not required:** building model measures or dashboards from scratch, verified-answer
visual authoring, or RTI.

## Quick Start

The Fabric Quick Start follows
[rasgiza/Fabric-Payer-Provider-HealthCare-Demo](https://github.com/rasgiza/Fabric-Payer-Provider-HealthCare-Demo),
with this repository's configuration and Copilot continuation.

1. **Check readiness.** Confirm [capacity, access, and licensing](lab-guide/00-prerequisites.md).
   You need an **approved empty Fabric workspace** to deploy; arrange the
   Studio and Cowork requirements before their stages.
2. **Download and import one notebook:** [Healthcare_Launcher.ipynb](Healthcare_Launcher.ipynb).
   On GitHub, use **Download raw file**, then import the `.ipynb` into that
   workspace. **Do not import or run every notebook manually.**
3. **Review, then run.** In **CONFIGURATION — Edit these values**, confirm
   the repository, published branch, and core-demo flags. Only then select
   **Run all**. The [full Fabric Quick Start](lab-guide/01-deploy-fabric.md#deploy-fabric-core)
   shows the import screen, exact settings, execution stages, and failure checks.
4. **Verify the foundation.** Confirm populated Gold tables, the refreshed model,
   and ontology deployment results. Ask **HealthcareHLSAgent**:
   `How many patients are there?` The unchanged full-load baseline contains
   **10,000 patients**; custom settings and incremental batches change that.
5. **Prepare before creating agents.** Inspect the semantic model, configure its
   **AI schema and AI instructions**, then inspect the ontology. Only afterward
   manually create, test, and publish the two specialists and continue to Studio.

## Follow the demo

### Part 1 — Deploy, inspect, and prepare

| Stage | Guide | Result |
|---|---|---|
| **0** | [Prerequisites and licensing](lab-guide/00-prerequisites.md) | Fabric, Copilot Studio, Microsoft 365 Copilot, and Cowork readiness |
| **1** | [Fabric Quick Start](lab-guide/01-deploy-fabric.md) | New empty-workspace deployment and foundation checks |
| **2** | [Data foundation](lab-guide/02-explore-the-data-foundation.md) | Lakehouses, notebook chain, and pipelines |
| **3** | [Model inspection and Prep for AI](lab-guide/03-prepare-semantic-model-for-ai.md) | Inspect existing measures, schema, relationships and limits; manually save AI schema/instructions |
| **4** | [Ontology and relationship inspection](lab-guide/04-ontology-and-relationships.md) | Verify automated deployment results, actual bindings, and a supported path before creating specialists |

### Part 2 — Create, integrate, publish, and use

| Stage | Guide | Result |
|---|---|---|
| **5** | [Manually create both Fabric specialists](lab-guide/05-configure-the-two-data-agents.md) | Source selection, complete instructions, varied questions, tests, and **publication of both agents** |
| **6** | [Integrate and test Copilot Studio](lab-guide/06-connect-copilot-studio.md) | Both tools, authentication, orchestration, and Analytics/Relationship/mixed-route checks |
| **6b** | [Curated Studio leadership experiences](solutions/FabricMCSDemos/README.md) | Original Revenue Cycle, Quality, and Pharmacy setup, packages, screenshots, and reports **before channel publication** |
| **7** | [Publish and test in Microsoft 365 Copilot](lab-guide/07-publish-to-microsoft-365-copilot.md) | Approved channel access and intended-user validation, after Studio integration works |
| **8** | [Cowork, Fabric IQ, and the final outcome](lab-guide/08-cowork-and-outcomes.md) | Follow the [original role/plugin walkthrough](cowork/README.md), review its output, and close the leadership story |

The curated **Studio and Cowork** instructions and assets are retained as published on this repo's
main branch. The packaged Studio agents use Analytics only; Cowork uses its own
authorized Fabric connection, not a Studio publishing channel.

## Finish: what you've achieved

**One prepared healthcare foundation → two published Fabric specialists →
tested Studio integration → approved Microsoft 365 access → a reviewed
leadership output in Cowork.**

Close with the **question, governed evidence, scope, limitations, and human
decision** supported by the final brief or artifact. The purpose is to show how
the same analytical foundation supports different leadership experiences—not
to rebuild dashboards or claim an automated clinical outcome.
Use the [final outcome checklist](lab-guide/08-cowork-and-outcomes.md#3-check-the-final-output)
to finish the demo.

## Architecture

```text
Synthetic healthcare domains
          |
          v
Bronze --> Silver --> Gold
          |
          +--> Semantic model --> Power BI / Analytics specialist
          +--> Ontology -------> Relationship specialist
          |                         |
          |                   Copilot Studio --> Microsoft 365 Copilot / Teams
          +--> Analytics ---------> Cowork + Fabric IQ --> reviewed Office files
          +--> Eventhouse/KQL ----> RTI alerts and dashboard (separate extension)
```

## Demonstrate and explore

- [Fabric presentation runbook](docs/scenarios/EXECUTIVE_DEMO_RUNBOOK.md) and
  [two-specialist Studio runbook](docs/scenarios/TWO_SPECIALIST_DEMO_RUNBOOK.md).
- [Fabric question library](docs/scenarios/SAMPLE_QUESTIONS.md),
  [provider use cases](docs/scenarios/PROVIDER_USE_CASES.md), and
  [readmission scenario and measurement limits](docs/scenarios/POST_DISCHARGE_READMISSION_PREVENTION.md).
- [RTI streaming](docs/optional/RTI_STREAMING_GUIDE.md) and
  [dashboard](docs/optional/RTI_DASHBOARD_GUIDE.md) are **optional extensions**.
- [Power BI authoring](docs/optional/POWERBI_DASHBOARD_GUIDE.md) retains the full
  report-building/DAX exercise; [systematic AI-readiness review](lab-guide/03-prepare-semantic-model-for-ai.md#optional-deep-dives-not-prerequisites)
  is an optional owner-led follow-up.
- [Repository map, sources, and detailed references](docs/README.md).

## Scope and credits

All data is synthetic. This repository is for demonstrations, learning, and
proofs of concept, not clinical decisions or a production healthcare platform.
Production use requires organization-specific integration, privacy, security,
governance, clinical validation, human review, and operational design.

Fabric content is adapted primarily from
[rasgiza/Fabric-Payer-Provider-HealthCare-Demo](https://github.com/rasgiza/Fabric-Payer-Provider-HealthCare-Demo),
excluding Foundry integration. Copilot Studio and Cowork leadership content is
preserved from Rafael's contributions to this repository. The numbered
navigation is inspired by
[nairsanjeev/FabricHackathon](https://github.com/nairsanjeev/FabricHackathon).
