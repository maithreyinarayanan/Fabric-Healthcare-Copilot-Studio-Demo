# Healthcare Analytics Agent: supplied configuration baseline

Related capture: [Healthcare Relationship Agent](relationship_agent.md), including
its [user-supplied instructions](relationship_agent_instructions.md) and visible
ontology entities. These are separate specialist configurations; neither
instruction block substitutes for the Studio orchestrator's instructions.

**Provenance: user-shared instructions and UI selection facts, November 17,
2026.** The [instructions](analytics_agent_instructions.md) preserve the user's
wording; only excessive blank spacing was normalized. The table inventory below
is a transcription of the shared UI selection facts, not an API export or live
workspace inspection. No private source, workspace, tenant or account IDs are
included.

The user reports a working **HealthcareAnalyticsAgent** over the
**HealthcareDemoHLS semantic model only**, consumed by the existing Copilot
Studio **Healthcare Intelligence Agent** alongside **HealthcareRelationshipAgent**.
The reported test, "Which providers have the highest denial rates?", returned
a ranked provider table with percentages and denied/total claim counts.
No live query was run to reproduce that result for this increment.

This is an editable configuration reference for comparison with the existing
agent, **not an importable solution, complete deployment, or claim that draft
and published settings match**. No agent, source binding or model was changed.

## Instructions to compare or copy

Use the complete contents of
[analytics_agent_instructions.md](analytics_agent_instructions.md), from `ROLE`
through the final response rule, as the user-supplied baseline. Do not silently
substitute the inherited SQL/DAX HLS instructions or proposed model guidance.

The supplied text is Fabric Analytics agent role/scope/response guidance. Its
reference to existing measures and Prep for AI does not mean the model's actual
Prep for AI text has been captured, changed or verified.

## Semantic-model table inventory

All entries belong to **HealthcareDemoHLS**, not a separate lakehouse source.
The capture covers table selection, not a complete column/measure allowlist.
Column selections differ per table; selection of a table does not mean every
column, identifier, or measure is exposed.

| Selected in shared UI | Intended analytical surface, subject to selected fields/measures |
|---|---|
| `agg_medication_adherence` | Adherence measures and selected adherence attributes, including `drug_class` and `therapeutic_area` |
| `dim_date` | Available date/period attributes |
| `dim_patient` | Selected population-comparison attributes |
| `dim_payer` | Payer categories |
| `dim_provider` | Provider comparisons/rankings |
| `dim_sdoh` | Selected community/social-determinant attributes |
| `fact_claim` | Governed claims, denial and financial measures |
| `fact_encounter` | Available encounter, readmission/risk and length-of-stay measures |

| Unselected in shared UI | Boundary for this capture |
|---|---|
| `agg_readmission_by_date` | Not a selected source table; do not prescribe querying it as the Analytics path |
| `dim_diagnosis` | Diagnosis-specific attributes are not enabled by this selection |
| `dim_medication` | Medication/generic-name dimension fields are not exposed through the selected schema |
| `fact_diagnosis` | Diagnosis-record analytics are not enabled by this selection |
| `fact_prescription` | Prescription/fill-record analytics are not enabled by this selection |

Adherence analysis by the selected aggregate's `drug_class` or `therapeutic_area`
is not the same as named-medication, prescription or pharmacy-fill analysis.
The retained underlying model can contain excluded tables and relationships;
these UI selections do not delete them. Existing governed measures can have
underlying model dependencies: do not infer their availability or correctness
solely from which table names are checked.

Readmission/risk questions remain within the supplied role when supported by
the selected encounter measures. Excluding `agg_readmission_by_date` is not
proof that all readmission measures are unavailable. Conversely, a broad scope
statement does not establish that an unavailable field or measure is exposed.

Relationship traversal belongs to **HealthcareRelationshipAgent**, using its
ontology relationships rather than independently reconstructed joins. Its
[supplied instructions and visible entities](relationship_agent.md) are captured
separately; exact source bindings and saved/published parity remain unverified.

## Keep the configuration layers separate

| Layer | Responsibility | Capture status |
|---|---|---|
| `HealthcareDemoHLS` model / Prep for AI | Business definitions, existing measures, model-specific DAX guidance and analytical schema | Exact current saved text and full field selections not established here |
| Fabric `HealthcareAnalyticsAgent` | Semantic-model source, analytical scope and response rules | User-supplied instructions and table-level UI selection captured |
| Fabric `HealthcareRelationshipAgent` | Ontology-grounded relationship paths and bounded examples | [Supplied instructions and UI-visible entities](relationship_agent.md) captured; full bindings and saved/published parity unverified |
| Copilot Studio `Healthcare Intelligence Agent` | Route intent; Analytics first for mixed requests, preserve exact result/filter scope, then Relationship; combine without treating examples as aggregates | User-reported working pattern; exact saved instructions are a later capture |

The inherited [Prep for AI guide](../HLS_AGENT_PREP_FOR_AI.md) is a useful
reference for model-layer responsibilities, not proof of the working model's
current configuration. It includes HLS-specific dual-source instructions and
broader examples/field lists; do not apply those wholesale to this capture.
The longer model-instruction text discussed separately was **not confirmed
saved** and is not recorded here as deployed.

Likewise, [DATA_AGENT_GUIDE.md](../DATA_AGENT_GUIDE.md),
[DATA_AGENT_INSTRUCTIONS.md](../DATA_AGENT_INSTRUCTIONS.md) and
`workspace/HealthcareHLSAgent.DataAgent` describe the inherited HLS SQL/DAX
agent, **not** a source definition for this semantic-model-only Analytics agent.
The inherited scorer in `tools/score_agent_instructions.py` checks that HLS
dual-source contract; it is not an acceptance test for this capture.

## Compare with the existing agent without recreating it

1. In Fabric, open the existing **HealthcareAnalyticsAgent** with the correct
   signed-in account. Confirm the selected item is the intended existing
   agent; do not create an agent, add a lakehouse SQL fallback, connect Git,
   or run the foundation launcher.
2. Read its current instructions before editing. Compare them with the
   [supplied baseline](analytics_agent_instructions.md). If an update is
   authorized, copy that text into the existing agent's instructions field.
   Record any intentional differences separately rather than silently
   rewriting the user-supplied baseline.
3. Inspect the existing **HealthcareDemoHLS semantic-model source** and compare
   checked tables with both inventories above. Expand each selected table to
   compare its actual columns and measures; this capture is insufficient to
   recreate those selections. Record differences; do not toggle fields merely
   to make a screenshot look identical.
4. Inspect the model's **Prep for AI** separately for business/DAX guidance,
   measure definitions and analytical schema. Agent instructions are not a
   replacement for that model-layer configuration.
5. Keep any private comparison notes/screenshots locally under gitignored
   `.local\`. Do not commit credentials, private identifiers, source URLs,
   patient records or complete private conversations.
6. If changes are later authorized, save deliberately and compare the saved
   result. Capture draft versus published state separately. Saving, publishing,
   billed testing and channel distribution are distinct actions; this repository
   increment performs none of them.

## Output interpretation and open boundaries

Keep actual outcomes separate from predicted risk; use percentages with relevant
denominators/volumes, financial currency and length-of-stay days. The provider
denial-rate test is **user-reported success**, not an expected numeric fixture:
no provider names, rankings or values are invented here.

The user additionally reports these measure semantics; compare them with the
actual governed model before treating them as independently verified:

| Measure | User-reported interpretation |
|---|---|
| Denial Rate | Denied claims divided by all claims |
| Collection Rate | Sum of paid amount divided by sum of billed amount |
| Denied Claims | Existing measure: `CALCULATE([Total Claims], fact_claim[denial_flag]=1)` |
| Adherent Rate | Adherent adherence rows divided by all adherence rows, **not distinct patients** |

The user also reports correcting month/day sorting and setting numeric date
fields' summarization to **None**. The precise saved model settings and
published parity have not been independently captured.

Prompt guidance and schema selections are **not security controls** or proof of
PHI enforcement. Use synthetic data, minimize identifiers, and do not infer
causation, certainty, diagnosis or clinical recommendations from model results.

Remaining unknowns are exact column/measure selections, current saved Prep for
AI, source IDs, draft/published parity, full Relationship source configuration,
and exact Studio orchestrator instructions.
They do not prevent preserving this concrete Analytics baseline now. No solution
export, cloud deployment, ontology migration or live validation is claimed.
