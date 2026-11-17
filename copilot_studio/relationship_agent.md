# Healthcare Relationship Agent: supplied configuration baseline

**Provenance: user-shared instructions and transcribed UI observations,
November 17, 2026.** The
[instruction baseline](relationship_agent_instructions.md) preserves the user's
wording, with excessive blank spacing normalized. The inventory below records
visible entities, not an API export, a complete source configuration, or live
verification. No private item, source, workspace or account IDs are included.

The user identifies **HealthcareRelationshipAgent** as the ontology specialist
used by the existing Copilot Studio **Healthcare Intelligence Agent** alongside
[HealthcareAnalyticsAgent](README.md). Its intended source for relationship
answers is **Healthcare_Demo_Ontology_HLS**, using ontology relationships
**rather than independently joining entities**.

This capture does not recreate, deploy, publish or migrate an agent or ontology.
The supplied instructions are not proof that every described path executes
successfully or that draft and published settings match.

## Instructions to compare or copy

Use the complete contents of
[relationship_agent_instructions.md](relationship_agent_instructions.md), from
`ROLE` through the final response rule, as the user-supplied baseline. Do not
silently replace it with inherited graph-agent instructions or new routing
recommendations.

The supplied routing phrases ("connected to", "associated with", "related to",
"journey", "treated by", "prescribed", "covered by", "show the relationship")
are **user-supplied intent cues**, not evidence of deterministic keyword routing
in Fabric or Studio.

The contract separates connected-record investigation from governed analytics:
**HealthcareAnalyticsAgent** remains authoritative for aggregate KPIs, rates,
financial totals, trends and rankings. Relationship answers explain the path
used and return **no more than 10 records unless the user asks for more**.
That limit bounds examples; it does not make the returned subset a population
count or a denominator for a rate.

## Ontology entities visible in the shared UI

The visible hierarchy is **Ontology > Healthcare_Demo_Ontology_HLS > Entity
types**. The following 11 entities appear with **grey checked controls**:

| UI-visible entity |
|---|
| `Claim` |
| `CommunityHealth` |
| `Diagnosis` |
| `Encounter` |
| `Medication` |
| `MedicationAdherence` |
| `Patient` |
| `PatientDiagnosis` |
| `Payer` |
| `Prescription` |
| `Provider` |

These are UI-observed available entities, **not proof that each can be selected
or scoped independently**. Entity names alone establish neither relationship
definitions/direction nor graph bindings, refresh status, access or successful
traversals. No edge names, keys or source identifiers are inferred here.

The partial UI also shows:

- **Ontology data sources** collapsed: the underlying sources are not visible.
- **Other data sources** expanded with no items visible in the captured area:
  this does not prove that no other sources exist.
- An **Azure AI search indexes** section: the visible section provides no
  evidence of configured indexes or their absence.
- A banner reading **"A newer version of the ontology is available"**; the
  remainder is truncated. This establishes no generation, retirement date or
  migration action.

A January 31, 2027 retirement warning was reported separately by the user in
earlier project context; it is **not established by this truncated screenshot**
and has not been independently verified here. Migration remains a separately
reviewed follow-up, not part of this configuration capture.

## Compare with the existing agent without changing the backend

1. In Fabric, open the existing **HealthcareRelationshipAgent** with the correct
   signed-in account. Confirm the intended item rather than creating a
   similarly named agent or assuming the inherited repository definition is
   identical to the working workspace.
2. Read the current agent instructions and compare with the
   [supplied text](relationship_agent_instructions.md). If an edit is authorized,
   copy that baseline into the existing agent's instructions field and record
   intentional differences separately. This guide performs no edit.
3. Inspect the existing **Healthcare_Demo_Ontology_HLS** source and compare the
   visible entity names with the inventory. Do not toggle grey controls,
   substitute a lakehouse SQL source, add independent joins, or claim that this
   inventory can reconstruct a complete source definition.
4. Record the actual underlying source bindings and relationship definitions
   and direction in a separately authorized comparison. Keep graph refresh
   status and any executed traversal evidence distinct from the visible list
   of entities. No live query or access retry is needed for this capture.
5. Keep private comparison notes/screenshots locally under gitignored `.local\`.
   Do not commit credentials, source URLs, private IDs, patient records or
   private conversations.
6. If changes are later authorized, compare the saved result and capture draft
   versus published settings separately. Saving, publishing, billed testing
   and Studio/channel availability are separate checkpoints; none occurred
   as part of this increment.

Do not run the inherited launcher or graph/ontology deployment scripts to
perform this comparison. Do not accept the newer-version banner as permission
to migrate or connect the working workspace to Git.

## Answer boundaries and remaining evidence

The instruction scope includes patient/encounter/provider/claim/payer,
diagnosis, prescription/medication, adherence and community-context
relationships. Those are **requested capabilities**, not an enumerated set of
verified ontology edges. The response must explain the actual returned
relationship path; if a required connection is absent, state that rather than
inventing a link.

Keep actual outcomes separate from predicted risk and never present risk as
certainty. Treat even synthetic patient information as sensitive: omit contact
information, addresses, policy numbers and other unnecessary identifiers.
Do not provide diagnoses, treatment recommendations or clinical advice.
Prompt instructions and grey checked controls are **not security controls**
or proof of PHI enforcement.

Source/item IDs, full relationship definitions/direction, underlying graph
bindings and refresh status, draft/published parity and executed successful
traversals remain unverified. Exact Studio orchestrator instructions are not
supplied by this increment. No solution export, complete deployment or live
validation is claimed.
