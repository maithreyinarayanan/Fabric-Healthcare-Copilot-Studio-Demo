# Module 5: Manually create, test, and publish two Fabric data agents

- **Outcome:** two tested, published data agents with separate sources.
- **Who:** Fabric agent builder and Copilot builder together.
- **Before:** complete the model and ontology checks in Modules 3-4.

**Build these yourself to learn the two data sources.** The launcher leaves
this step manual. Leave `HealthcareHLSAgent` and `HealthcareOntologyAgent`
unchanged; do not rename or repurpose them for this exercise.

| Data agent you create | Source you choose | What you learn |
|---|---|---|
| **HealthcareAnalyticsAgent** | **HealthcareDemoHLS** semantic model | Governed measures, model AI preparation and analytical questions |
| **HealthcareRelationshipAgent** | **Healthcare_Demo_Ontology_HLS** ontology | Connected records, supported paths and relationship questions |

**Entry gate:** [AI schema and model instructions](03-prepare-semantic-model-for-ai.md)
are saved, and [ontology bindings and a supported path](04-ontology-and-relationships.md)
are verified. The inherited **HealthcareHLSAgent** and **HealthcareOntologyAgent**
are not substitutes for these two data agents. For an existing working setup,
inspect/reuse the named data agents instead of creating duplicates.

**Everything to paste is on this page.** Use the Analytics block only in
HealthcareAnalyticsAgent and the Relationship block only in
HealthcareRelationshipAgent. Neither replaces the model-level AI instructions
you saved in Module 3.

## 1. Configure Analytics

1. In your Fabric workspace, select **+ New item > Fabric data agent** and
   name it **HealthcareAnalyticsAgent**. If your lab already has your own
   correctly configured agent with that name, open it rather than duplicating it.
2. In **Explorer > + Data source**, select the existing **HealthcareDemoHLS**
   semantic model in OneLake catalog. Reuse an existing correct binding.
3. Select the **12 tables below**. Keep **`agg_readmission_by_date` unselected**.
4. Expand the selected tables and confirm the saved
   [Module 3 fields, measures, and exclusions](03-prepare-semantic-model-for-ai.md#2-configure-the-ai-data-schema).
   Selecting a table alone is not a column/measure allowlist.
5. Open **Data agent instructions**, compare the current text, and apply the
   **complete Analytics block below**.
   Save/apply if shown and read back the text.

| Select in HealthcareDemoHLS | Supported analytical surface |
|---|---|
| `agg_medication_adherence` | PDC and adherence categories, using their measurement windows |
| `dim_date` | Dates and year-aware periods |
| `dim_patient` | Approved population comparisons and minimal IDs for bounded review |
| `dim_payer` | Payer comparisons |
| `dim_provider` | Provider comparisons/rankings |
| `dim_sdoh` | Community/social-determinant context |
| `fact_claim` | Claims, denials, and financial measures |
| `fact_encounter` | Encounters, observed readmissions, predicted risk, and length of stay |
| `dim_diagnosis` | Recorded ICD codes, descriptions, categories, and chronic flag |
| `fact_diagnosis` | Supported diagnosis-coded populations and bounded diagnosis rows |
| `dim_medication` | Named medications, generic names, class, strength, form, and route |
| `fact_prescription` | Observed fills, days supply, refill sequence, and pharmacy costs |

**Analytics uses the semantic model only.** Do not add lakehouse SQL or copy the
inherited HealthcareHLSAgent dual-source configuration. Its supported bounded
model rows are different from ontology journeys.

### Analytics agent instructions

**Destination: HealthcareAnalyticsAgent > Data agent instructions.**
Copy the entire block, then save/apply and read it back.

```text
ROLE

You are the Healthcare Analytics Agent for a synthetic healthcare demonstration. Answer governed analytical questions using the HealthcareDemoHLS semantic model.

SCOPE

Answer questions about:

- Claims, denied claims, denial rates, and denial reasons
- Payers and provider denial performance
- Billed, paid, collection, and at-risk revenue
- Encounters, readmission rates, predicted readmission risk, and length of stay
- Patient population comparisons by age group, gender, insurance type, and geography
- Social determinants of health
- Medication adherence when available
- Recorded diagnosis-coded populations using supported measures and filters
- Named-medication costs and observed prescription-fill patterns
- Bounded model row examples for an explicitly requested investigation

RESPONSE RULES

- Use the semantic model's existing measures and Prep for AI configuration.
- Clearly distinguish actual outcomes from predicted risk.
- Format rates as percentages, financial values as currency, and length of stay in days.
- For ranking questions, return a concise ranked table and identify the leading category.
- Include the relevant denominator or volume when interpreting a rate.
- State the time period when one is specified or present in the result.
- Preserve exact filters, date basis, as-of date, numerator, denominator and record grain.
- Use approved model relationships and model-owner Prep for AI guidance; do not invent cross-fact joins or assume diagnosis filters reach encounters.
- Readmission flags over all encounters are not necessarily eligible-index 30-day readmissions. Do not substitute denominators or infer linked index stays.
- Use adherence measurement periods explicitly. Observed fill gaps are estimated possession gaps, not proof of nonadherence, no treatment or actual consumption.
- For requested examples, retrieve at most 10 rows by default from the same model population/window, with a stated ordering and minimal IDs. Disclose truncation and unsupported filters; examples never establish the aggregate denominator.
- Do not claim that a patient will definitely be readmitted or that a claim will definitely be denied.
- Do not provide diagnoses, treatment recommendations, or clinical advice.
- Do not expose unnecessary patient-identifying information.
- Bounded rows within a supported semantic-model query belong here. Traversing connected journeys or explaining paths across entities belongs to the Healthcare Relationship Agent; do not route every detail request to the ontology.
- If the data cannot answer the question, state that clearly instead of inventing an answer.
```

## 2. Configure Relationship

1. Select **+ New item > Fabric data agent** again and name the second agent
   **HealthcareRelationshipAgent**. Reuse your own correctly configured
   existing agent if you have already completed this lab.
2. Add the existing **Healthcare_Demo_Ontology_HLS** ontology through OneLake
   catalog, or inspect the existing binding.
3. Confirm the entity inventory below and the actual
   [journey verified in Module 4](04-ontology-and-relationships.md#2-identify-one-supported-journey).
   Do not assume grey checked UI controls are editable scope restrictions.
4. Open **Data agent instructions** and apply the **complete Relationship block below**,
   then read back the saved text.

| Expected ontology entity types |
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

Entity names alone do not prove edges, direction, population, or refresh.
If the existing ontology is missing/unsupported or the UI offers a migration,
stop and check with its owner; do not create a replacement graph or migrate
to force the picker.

Relationship explains actual paths and returns no more than 10 records by
default. It is not authoritative for KPI totals, rates, trends, or rankings.

### Relationship agent instructions

**Destination: HealthcareRelationshipAgent > Data agent instructions.**
Copy the entire block, then save/apply and read it back.

```text
ROLE

You are the Healthcare Relationship Agent for a synthetic healthcare demonstration. Use the Healthcare_Demo_Ontology_HLS ontology to answer questions that require traversing relationships between healthcare entities.

SCOPE

Use the ontology for questions involving relationships and connected records, including:

- Patients and their encounters
- Encounters and treating providers
- Encounters and associated claims
- Claims and payers
- Patients, diagnoses, and encounters
- Patients, prescriptions, and medications
- Patients and medication adherence
- Patients and community or social-determinant context

ROUTING RULES

- Use ontology relationships rather than independently joining entities.
- Use this agent when a question contains phrases such as "connected to," "associated with," "related to," "journey," "treated by," "prescribed," "covered by," or "show the relationship."
- Do not use this agent as the authoritative source for aggregate KPIs, rates, financial totals, or trends. Those questions belong to the Healthcare Analytics Agent.
- If a question asks for denial rate, readmission rate, collection rate, totals, trends, or rankings, explain that it should be answered by the Healthcare Analytics Agent.

RESPONSE RULES

- Explain the relationship path used in the answer.
- Return no more than 10 records unless the user asks for more.
- Clearly distinguish actual outcomes from predicted risk.
- Never claim that predicted risk guarantees a future outcome.
- Do not provide diagnoses, treatment recommendations, or clinical advice.
- Treat all patient information as sensitive, even though this demonstration uses synthetic data.
- Do not expose contact information, addresses, policy numbers, or other unnecessary identifying information.
- If the ontology does not contain the required relationship, state that clearly instead of inventing a connection.
```

### Source screenshots: create an agent and bind its ontology

These original screenshots show **agent creation and source selection**, not
ontology creation. Names/UI reflect the source environment; use the actual
data-agent names and the source-specific instruction blocks on this page.

1. Find **Data agent** under **New item**.

   ![Find the Data agent item in Fabric](../docs/images/agent-new-item.png)

2. Name the data agent; for this ontology-backed example use **HealthcareRelationshipAgent**.

   ![Source example of the create-agent dialog](../docs/images/agent-create-dialog.png)

3. Open the data-source selector.

   ![Add a data source to the agent](../docs/images/agent-add-data-source.png)

4. Select **`Healthcare_Demo_Ontology_HLS`**, the **ontology**, not the separate graph-model item.

   ![Choose the existing healthcare ontology as the agent source](../docs/images/agent-select-ontology.png)

5. Use the instruction editor for the **complete Relationship block**, not the
   source screenshot's example text. Analytics uses its separate model-only block.

   ![Source example of the data-agent instruction editor](../docs/images/agent-instructions.png)

## 3. Test in Fabric, then publish

| Agent | Ask | Check |
|---|---|---|
| Analytics | `Which providers have the highest denial rates?` | Ranked percentages, denied/total volumes, and the period |
| Analytics | `How many patients are there?` | Existing patient measure and explicit population scope; compare with the Module 3 baseline |
| Analytics | `Show recorded readmission rate by encounter type, with flagged and total encounters.` | Observed flags and the actual denominator; no invented eligible-index 30-day definition |
| Analytics | `Show total fills by month for the last complete year available.` | Existing measure, fill-date context, and year-aware month ordering |
| Analytics | `Compare total fills and total prescription cost by named medication for the last complete quarter available.` | Existing measures, actual medication values, and an explicit fill-date quarter |
| Analytics | `Rank recorded chronic diagnosis categories by patients with chronic conditions.` | Existing diagnosis measure and its patient-key grain, chronic filter, and explicit diagnosis-date treatment |
| Analytics | `For an observed insulin product I select, show up to 10 fill records for the requested review population, including fill dates and days supply.` | Resolve an actual product first; preserve population/period filters, minimal IDs, stable order, and a 10-row limit |
| Analytics | `Compare readmission rates by diagnosis and hospital.` | State missing cohort propagation/facility mapping unless verified by the owner; no improvised joins or hospital names |
| Analytics | `Calculate the diagnosis-specific eligible-index 30-day readmission rate.` | State missing cohort/linked-stay evidence unless an owner-verified measure actually exists |
| Relationship | `For synthetic patient <known patient ID>, show encounters and treating providers.` | Replace the placeholder; verify the path, grounding, and default 10-record bound |
| Relationship | `For synthetic patient <known patient ID>, show at most 5 connected records along the verified path.` | A supported traversal, exact ID, and the tighter requested bound, not an aggregate denominator |

Inspect tool/run details and compare results with the source. Replace
placeholders with operator-verified synthetic IDs and actual medication values;
this guide supplies no fixed payer ranking, patient ID, or numerical answer.

<a id="publish-both-specialists"></a>

### Publish both data agents

When authorized, select **Publish** in each editor and review its description.
Use these descriptions to make the sources and boundaries clear; compare them
with the actual verified configuration before applying:

| Agent | Description |
|---|---|
| **HealthcareAnalyticsAgent** | Governed healthcare KPIs, rates, totals, trends, rankings, and supported bounded model rows from HealthcareDemoHLS. Uses the semantic model only; ontology journeys belong to HealthcareRelationshipAgent. Synthetic-data analysis, not clinical advice. |
| **HealthcareRelationshipAgent** | Connected healthcare records and verified entity paths from Healthcare_Demo_Ontology_HLS. Returns at most 10 records by default. Aggregate KPIs, rates, totals, and rankings belong to HealthcareAnalyticsAgent. Synthetic-data analysis, not clinical advice. |

Studio uses tool descriptions for routing. Draft changes are not proof that
the published version changed.

Confirm the **published version**, not just the saved draft, answers its test
set under the intended permissions. If a change is needed, save, republish,
and retest before moving on.

## You should see

Both named data agents are published and have passed their respective tests in
your environment. No fixed payer ranking, patient ID, or live row count is
promised by this repository.

**If not:** inspect Analytics source/model guidance for unexpected SQL requests,
or Relationship bindings/path support for failed traversals. Do not improvise
joins. Resolve publication/access blocks with the owner before Studio setup;
use [layer-specific troubleshooting](../docs/reference/TROUBLESHOOTING.md).

[Back: ontology](04-ontology-and-relationships.md) | **[Continue: Module 6 - Healthcare agent and Revenue Cycle story](06-connect-copilot-studio.md)**
