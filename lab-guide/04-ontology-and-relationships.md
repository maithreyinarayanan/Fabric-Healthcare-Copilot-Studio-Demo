# Module 4: Inspect the ontology and relationships

- **Outcome:** verified ontology bindings and one supported synthetic-record path.
- **Who:** Fabric/ontology owner, with the Copilot builder.
- **Before:** complete [Module 3](03-prepare-semantic-model-for-ai.md); model and ontology are distinct sources.

> [!IMPORTANT]
> **Inspect the existing ontology here; do not create a data agent yet.**
> The required model-level AI schema and instructions are in
> [Module 3](03-prepare-semantic-model-for-ai.md). The two data agents are
> created, instructed, tested, and published together in **Module 5**.

## What the launcher creates, and what remains manual

| Item | Actual setup path in this checkout |
|---|---|
| **`Healthcare_Demo_Ontology_HLS`** | Launcher **Cell 9** calls `scripts/deploy_ontology_agent.py` to create/configure the definition-backed ontology |
| **Ontology child graph / standalone `Healthcare_Demo_Graph` fallback** | Cell 9 invokes **`NB_Deploy_Graph_Model`**; inspect the actual selected graph name/ID, bindings, data load and queries rather than assume a separate named item exists |
| **`HealthcareOntologyAgent`** | Created by Cell 9 when **`DEPLOY_ONTOLOGY_AGENT=True`**; Cell 11 checks status |
| **Our two data agents** | **Manual in Module 5:** `HealthcareAnalyticsAgent` and `HealthcareRelationshipAgent` are not those inherited agents |
| **Model Prep for AI** | **Manual in Module 3:** a model's existence does not establish its saved AI schema/instructions |

These are **automation attempts, not guaranteed outcomes**. Inspect Cell 9's
actual result, graph-notebook execution, and source bindings. Do not rerun the
whole launcher or migrate an existing ontology to repair a missing item.

**Why some instructions look manual:** adding an ontology as a **data source
to a manually created agent** is a separate operation from creating the ontology.
The source screenshots show that binding step; they are now in Module 5.
Upstream also documents a separate newer-UI ontology deployment that is **not
implemented in this checkout**. This launcher requests the inherited
definition-backed generation-1 path, not a side-by-side new-UI migration.
Check [current ontology guidance](https://learn.microsoft.com/fabric/iq/ontology/overview)
with the owner if version compatibility blocks the lab.

## Why use the healthcare ontology?

The primary ontology use case is **cross-system patient journey and
care-coordination investigation**. Healthcare data is usually split across
clinical encounters, diagnoses, pharmacy activity, providers, claims, payers,
and community-risk data. The ontology gives those records a shared business
vocabulary and makes their relationships traversable without asking each user
or agent to reconstruct the joins.

The source Fabric walkthrough uses questions such as:

- Which providers prescribed this patient's medications, what are their
  specialties, and which payers cover the prescriptions?
- Trace a denied claim from patient and encounter to submitting provider,
  payer, and denial reason.
- Show a patient's encounters, treating providers, diagnoses, prescriptions,
  adherence, and community-risk context as one connected journey.
- Identify the treating provider, prescribing provider, payer, or
  care-management team associated with a recorded risk.

These are investigation examples, not promises that every path is configured.
Check actual bindings and edges before using an example. A recorded association
does not determine who should make a clinical decision.

This complements rather than replaces the semantic model:

| Need | Foundation experience | Current two-data-agent route |
|---|---|---|
| Counts, rates, trends, rankings, and KPIs | Semantic model through `HealthcareHLSAgent` | `HealthcareAnalyticsAgent` |
| Named records and auditable row-level detail | Gold lakehouse through the combined HLS agent | Only detail actually supported by the selected model; no SQL fallback |
| Multi-hop entity relationships | Inherited ontology agent | `HealthcareRelationshipAgent` over verified ontology paths |

Use the [source graph questions](../docs/scenarios/SAMPLE_QUESTIONS.md#graph-agent-healthcare-ontology-agent)
and [foundation configuration](../docs/reference/FABRIC_AGENT_INSTRUCTIONS.md)
for the inherited experience. Use the data-agent instructions in Module 5 for
the Studio route; do not paste combined HLS instructions into Analytics.

## 1. Find the ontology

1. In the Fabric workspace, open `Healthcare_Demo_Ontology_HLS`.
2. Inspect entity types such as **Patient**, **Encounter**, **Claim**,
   **Provider**, **Payer**, and **Medication**.
3. With the owner, inspect their data bindings and the actual relationship
   definitions/direction. Compare against the curated source tables.
4. Check graph/binding refresh status. An entity's presence does not prove a
   particular relationship path works.

   **You should see:** the actual entity definitions, source bindings and refresh
   status. **If not:** check access/version with the owner using Section 3 below;
   do not deploy another ontology.

The [source ontology definitions](../ontology) and deployment helpers are
retained for owners. They are **not** instructions to redeploy a working
ontology during this walkthrough.

## 2. Identify one supported journey

Choose a synthetic patient ID that the owner can verify in the data. Inspect
whether the actual ontology supports that patient's encounters and treating
providers.

Record the path you expect to test in Module 5. Do not assume that every
conceptual combination of entities is a real edge or that a model relationship
and an ontology path are interchangeable.

**You should see:** a known synthetic ID and an owner-verified path to test.
**If not:** do not invent an edge or use unrelated records to fill the gap.

| Question | Correct source |
|---|---|
| Which providers have the highest denial rates? | Analytics data agent: governed model measures |
| Which encounters and providers are connected to this patient? | Relationship data agent: verified ontology paths |
| Which payer has most denied claims, and what are connected examples? | Analytics first, then Relationship with the exact returned payer and filters |

Examples do not establish the denominator of an aggregate. Linked records do
not establish causation or support a clinical recommendation.

## 3. Handle version or binding gaps safely

The deployment helper refuses to replace an incompatible existing ontology,
requires tracked refresh completion and queries a Patient/Encounter/Provider
path. Those checks must still pass in your tenant; product generations and
APIs are not guaranteed compatible by the repository.

If the ontology is missing, unsupported in the picker, or reports a newer
version, stop and confirm access/version with its owner. Do not migrate it,
create a replacement graph, or independently join records to force a result.

The launcher includes inherited ontology/graph setup, but successful deployment
output alone does not verify usable traversals. The
[Relationship source reference](../docs/reference/DATA_AGENT_GUIDE.md#step-3---open-the-relationship-agent-and-confirm-its-ontology)
documents the supplied baseline and its limits.

## You should see

You have located the ontology, checked source bindings with the owner, and
identified a supported path and a known synthetic ID. Actual agent traversal
is tested in the next module; do not mark it successful yet.

If no path is supported, resolve that foundation gap before the two-data-agent
Studio route. The curated packaged Analytics-only agents use a different path,
not proof that Relationship works.

[Back: model and Prep for AI](03-prepare-semantic-model-for-ai.md) | **[Continue: Module 5 - two data agents](05-configure-the-two-data-agents.md)**
