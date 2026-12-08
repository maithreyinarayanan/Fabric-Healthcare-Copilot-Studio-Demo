# Getting started

**One shared journey: Fabric evidence, a Healthcare agent briefing and a Cowork deck.**

Follow a revenue-cycle leader's question: **where are claim denials
concentrated, what connected examples can we investigate, and what should
we bring to the payer meeting?**

You will use the **Healthcare Intelligence Agent** in Studio to prepare a
reviewed Revenue Cycle briefing, then Cowork to build a **six-slide PowerPoint**.
Revenue Cycle is Rafael's scenario with sample questions/prompts, **not an
additional Studio agent**.

## Before you begin

- A **dedicated empty Fabric workspace** on approved capacity.
- Access to **Copilot Studio** and **Cowork**, including the tools used in this lab.
- **Synthetic data only**, in your own organization's demo environment.

**Start with [Module 0: readiness](lab-guide/00-prerequisites.md).** It links
the service prerequisites and Microsoft Learn licensing references in one place.

## Work together, on the same path

- **Fabric builder:** lead deployment and source preparation in Modules 1, 3-4;
  Module 2 is optional. Hand over the verified model, saved AI
  preparation, ontology bindings, a supported synthetic ID/path and comparison results.
- **Both builders:** complete Module 5 together so the published data agents
  match the prepared sources and intended-user permissions.
- **Copilot builder:** lead Modules 6-7; review source/tool evidence with the
  Fabric builder. Studio and Cowork need their own connections and checks.
- **Resource owners:** approve costs before deployment and reconcile retention
  or removal in Module 8.

One person can fill several roles. Use each checkpoint to confirm readiness
before handing over to the next builder.

## Follow three phases

### 1. Fabric foundation

- [0. Check readiness](lab-guide/00-prerequisites.md).
- [1. Deploy and verify](lab-guide/01-deploy-fabric.md).
- [2. Optional: explore notebooks, pipelines and Gold](lab-guide/02-explore-the-data-foundation.md).

**One import route:** Module 1 shows how to download the raw
[`Healthcare_Launcher.ipynb`](Healthcare_Launcher.ipynb) and import it into
Fabric. Enter your workspace ID and confirm the target before **Run all**;
leave the public source and deployment defaults unchanged. Do not import every
notebook, install local Python, clone the repository or create a GitHub PAT.
The launcher triggers the foundation notebooks for you.

**You should see:** a successful required pipeline run, populated Gold tables,
a refreshed model and verified ontology/graph results.

Already have a working foundation? **Do not run the launcher against it.**
Confirm the Module 1 foundation checks with its owner, then continue to
**Module 3**. If you want to understand how the data was built, take the
**optional Module 2 tour** first. Do not rerun ETL for that tour.

<a id="2-ai-preparation-and-specialists"></a>

### 2. AI preparation and data agents

- [3. Save model Prep for AI](lab-guide/03-prepare-semantic-model-for-ai.md).
- [4. Confirm the ontology source and a supported path](lab-guide/04-ontology-and-relationships.md).
- [5. Create, test and publish your two data agents](lab-guide/05-configure-the-two-data-agents.md).

**You should see:** saved model preparation, a supported ontology path, and
working **HealthcareAnalyticsAgent** and **HealthcareRelationshipAgent**.
You build these two agents yourself to learn the different data sources,
instructions and publishing steps. Leave the inherited HLS/Ontology agents
unchanged; they are not substitutes.

### 3. Copilot experiences and close

- [6. Test the Healthcare agent and follow the Revenue Cycle prompts](lab-guide/06-connect-copilot-studio.md).
- [7. Connect Cowork and review the six-slide payer deck](lab-guide/07-cowork-and-outcomes.md).
- [8. Review the briefing and deck, then clean up](lab-guide/08-reconcile-and-cleanup.md).

**You should see:** a reviewed Studio briefing and an actual six-slide
PowerPoint whose measures and scope match returned evidence, with resource/
billing ownership accounted for. Supply the verified payer and period when
you start the separate Cowork conversation.

## How to use each module

- Read **Outcome / Who / Before** at the top.
- Follow the numbered actions, then check **You should see**.
- If a check fails, stop at that layer and use its safe troubleshooting step.
- Use **Continue** at the bottom. Optional tours and expandable deep dives
  explain more; they are not additional setup requirements.

Full copy-and-paste schemas and instructions stay beside their required setup
steps. The [Cowork walkthrough](cowork/README.md) remains at the exact handoff.
Rafael's [packaged Studio examples](solutions/FabricMCSDemos/README.md), including
scorecard-generation examples, remain references; importing them is **not
required** for the Healthcare agent scenario. Optional
[publication](docs/optional/PUBLISH_TO_MICROSOFT_365.md), email,
Quality/Pharmacy personas and RTI are outside the required path.

[Back: overview](README.md) | **[Continue: Module 0 - readiness](lab-guide/00-prerequisites.md)**
