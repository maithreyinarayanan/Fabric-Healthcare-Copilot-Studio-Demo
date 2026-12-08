# Healthcare analytics with Fabric and Copilot Studio

**From synthetic claims to a better-prepared payer meeting.**

A hands-on, modular guide for Fabric and Copilot builders working together.
Build a shared data foundation, ask governed questions, and turn verified
revenue-cycle evidence into a reviewed briefing and payer-meeting deck.

## What you'll build

- **A Fabric foundation:** synthetic data, Bronze/Silver/Gold lakehouses,
  notebooks, pipelines, a semantic model and an ontology.
- **Two Fabric data agents you create:** Analytics for measures; Relationship for connected records.
- **One Copilot Studio agent:** connect both data agents to **Healthcare
  Intelligence Agent**, then follow Rafael's **Revenue Cycle scenario** using
  sample questions and prompts to prepare a reviewed payer-meeting briefing.
- **A Cowork experience:** use Revenue Cycle Leader with its own Fabric IQ and
  PowerPoint connection to produce a reviewed **six-slide payer-meeting deck**.

Both Studio and Cowork are part of the learning path. Revenue Cycle is the
**use-case story, not an additional Studio agent**. Rafael's packaged examples,
email delivery, channel publication and streaming are separate references/extensions.

## Who this is for

- **Fabric builders** preparing data, model definitions and relationship context.
- **Copilot builders** connecting trusted sources and reviewing generated outputs.
- **Teams learning together** through one shared Revenue Cycle story, not two
  disconnected demos.

## Start here

### [Open the Getting Started guide](GETTING_STARTED.md)

Check readiness, understand the handoff, then follow the required modules.
**Module 2 is an optional data tour**; continue from Module 1 to Module 3 if
you want to start preparing your AI sources.
The deployment route imports **one launcher notebook** into Fabric; no local
Python, repository clone, private-repository access or GitHub token is required.

> **Use synthetic data in your own approved demo environment.**
> Follow each module's checkpoint to test the setup yourself.

<a id="architecture"></a>

## How it works

![Data flow: Gold feeds the model and ontology; Analytics and Relationship data agents connect to one Healthcare Intelligence Agent in Studio. Revenue Cycle is the scenario. Cowork has its own authorized connection.](docs/images/architecture/healthcare-learning-path.svg)

- **Data to evidence:** the pipeline turns generated CSV files into curated
  Gold tables. Gold feeds the **model's governed measures** and the
  **ontology's bound relationship context**.
- **Evidence to Studio:** the Healthcare Intelligence Agent uses Analytics for
  the aggregate question and Relationship for supported connected examples.
  Follow Revenue Cycle prompts in that same Healthcare agent; no second
  Studio agent or solution import is required.
- **Evidence to Cowork:** Revenue Cycle Leader independently queries Fabric IQ
  and uses PowerPoint. There is **no automatic Studio handoff**, shared
  conversation state or transferred permission grant.

**Read the colors:** gray = data foundation; blue = governed analytics;
purple = relationship context; green = customer-facing experiences.
The arrows show data and tool access. Studio and Cowork use separate connections.

<a id="follow-the-demo"></a>

## Learning path

### Fabric foundation

- [0. Check readiness](lab-guide/00-prerequisites.md) - access, approved capacity and costs.
- [1. Deploy once](lab-guide/01-deploy-fabric.md) - import the launcher and verify its results.
- [2. Optional: explore notebooks and data](lab-guide/02-explore-the-data-foundation.md) - learn how CSV reaches Gold without rerunning ETL.

<a id="ai-preparation-and-specialists"></a>

### AI preparation and data agents

- [3. Prepare the model for AI](lab-guide/03-prepare-semantic-model-for-ai.md) - save the schema and instructions.
- [4. Confirm the ontology source](lab-guide/04-ontology-and-relationships.md) - check bindings and a supported path.
- [5. Create and publish two data agents](lab-guide/05-configure-the-two-data-agents.md) - learn each source, configure instructions and test.

### Copilot experiences and close

- [6. Connect the Healthcare agent and follow the Revenue Cycle story](lab-guide/06-connect-copilot-studio.md).
- [7. Use Cowork and build the deck](lab-guide/07-cowork-and-outcomes.md).
- [8. Reconcile and clean up](lab-guide/08-reconcile-and-cleanup.md).

## More resources

- **Present:** [Revenue Cycle runbook](docs/scenarios/REVENUE_CYCLE_BUILDER_RUNBOOK.md)
  and the [secondary interactive journey](https://maithreyinarayanan.github.io/Fabric-Healthcare-Copilot-Studio-Demo/).
  The site reflects changes only after its Pages deployment; GitHub guides are primary.
- **Go deeper:** [reference library, optional extensions and source credits](docs/README.md).
- **Get unstuck:** [troubleshooting](docs/reference/TROUBLESHOOTING.md).
  Use an approved **empty workspace** for deployment; never blindly rerun a
  partial deployment or bypass the target safeguards.
- **Prepare a walkthrough:** [presenter resources and screenshot checklist](docs/README.md#setup-screenshot-coverage).

This lab is for learning, not clinical advice or production patient data.
