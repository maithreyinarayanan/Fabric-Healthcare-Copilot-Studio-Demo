# Fabric Data Agent Setup Guide

Reuse the two existing data agents in Fabric, or create them manually
after a new foundation deployment if they do not exist. Then continue to
[Copilot Studio setup](COPILOT_STUDIO_SETUP_GUIDE.md). This guide contains both
agents' full instructions in one place, including the approved Cowork Analytics
scope expansion.

## Before you begin

- Check [prerequisites and Copilot licensing](../../lab-guide/00-prerequisites.md)
  for Fabric capacity/tenant settings, Studio environment funding and channel
  licensing before building or testing.
- Sign in to [Microsoft Fabric](https://app.fabric.microsoft.com) with access to
  the existing workspace, agents and underlying sources. Editing requires
  appropriate maker permissions; reading data does not require broad admin
  grants.
- Confirm the existing `HealthcareDemoHLS` semantic model and
  `Healthcare_Demo_Ontology_HLS` ontology are available. Do not redeploy an
  existing backend or create duplicate agents.
- Complete [model inspection and Prep for AI](../../lab-guide/03-prepare-semantic-model-for-ai.md)
  and [ontology inspection](../../lab-guide/04-ontology-and-relationships.md) **before
  creating the data agents**. Agent-level instructions do not replace saved
  model AI schema/instructions.
- Work with synthetic data only. Do not run the inherited launcher, connect
  the working workspace to Git, or migrate the ontology.

The November 17, 2026 baseline selected eight Analytics tables and excluded
diagnosis, named-medication and prescription detail. That history remains in
Git. The Analytics guidance below is the approved November 30 revision; the
Relationship block remains the supplied baseline. These are instructions to
apply and test, not an API export or proof of live configuration.

## Step 1 - Open the Analytics agent and confirm its source

1. In Fabric, select **Workspaces**, open the existing healthcare workspace,
   and open **HealthcareAnalyticsAgent**.
2. In the agent's **Explorer**, expand **HealthcareDemoHLS**.
3. Confirm this agent uses the **semantic model only**. Do not add a lakehouse
   SQL fallback or copy the legacy HealthcareHLSAgent's dual-source setup.
4. Compare the table checkboxes with the inventory below. Expand each selected
   table to inspect its fields; table selection is not a full column/measure
   allowlist. Add the four approved tables and fields below; compare both the
   agent selections and the model's Prep for AI schema.

**If this data agent does not exist in your new workspace:** select **+ New
Item**, search for **Fabric data agent**, select it and name it
**HealthcareAnalyticsAgent**. In the **OneLake catalog**, select the existing
**HealthcareDemoHLS** semantic model and **Add**. For an existing empty agent,
use **Explorer > + Data source** to open that picker. Then compare the table
scope below and have the model owner approve the necessary field selections.
Do not add SQL as a fallback or assume this manual operation is a packaged
import. Model Read access suffices for data-agent queries; editing the model's
Prep for AI requires Write.

| Target selection after applying this revision | Analytical surface |
|---|---|
| `agg_medication_adherence` | Adherence, including selected `drug_class` and `therapeutic_area` attributes |
| `dim_date` | Available date/period attributes |
| `dim_patient` | Selected population-comparison attributes |
| `dim_payer` | Payer comparisons |
| `dim_provider` | Provider comparisons/rankings |
| `dim_sdoh` | Community/social-determinant attributes |
| `fact_claim` | Claims, denial and financial measures |
| `fact_encounter` | Encounter, readmission/risk and length-of-stay measures |
| `dim_diagnosis` | Recorded ICD codes, descriptions, categories and chronic flag |
| `fact_diagnosis` | Diagnosis-coded populations and bounded recorded diagnosis rows |
| `dim_medication` | Named medications, generic names, class, strength, form and route |
| `fact_prescription` | Observed fills, days supply, refill sequence and pharmacy costs |

| Keep unselected |
|---|
| `agg_readmission_by_date` |

**Expected result:** Analytics is bound to the existing semantic model with
the intended analytical schema, not a second SQL source.

This is a **12-table target**, not a claim that the live agent has changed.
Readmission measures through `fact_encounter` remain available even though
`agg_readmission_by_date` stays unchecked.

### Fields and relationship limits to check with the model owner

Enable these in the agent and the model's **Prep data for AI** schema where
supported; keep existing governed measures authoritative. The complete current
model-owner block is in Section 4 of [Prep for AI](HLS_AGENT_PREP_FOR_AI.md).

| Surface | Necessary fields/measures from the repository model |
|---|---|
| Recorded diagnoses | `dim_diagnosis`: `icd_code`, `icd_description`, `icd_category`, `is_chronic`; `fact_diagnosis`: `diagnosis_id`, `icd_code`, `diagnosis_type`, `diagnosis_sequence`, `present_on_admission`, `diagnosis_date_key`; `Unique Diagnoses`, `Chronic Diagnoses`, `Patients with Chronic Conditions` |
| Medication identity | `dim_medication`: `medication_name`, `generic_name`, `rxnorm_code`, `drug_class`, `therapeutic_area`, `strength`, `form`, `route`, `is_chronic` |
| Observed fills | `fact_prescription`: `prescription_id`, `prescription_group_id`, `fill_date_key`, `fill_number`, `days_supply`, `quantity_dispensed`, `refills_authorized`, `is_chronic_medication`, `pharmacy_type`, `total_cost`, `payer_paid`, `patient_copay`; existing pharmacy measures |
| Exact bounded examples | `dim_patient[patient_id]`, `is_current`; `dim_provider[provider_id]`, `is_current`; `fact_encounter[encounter_id]`, `encounter_date_key`, `admission_type`, `encounter_type`, `readmission_flag`; `fact_claim[claim_id]`, status, flag, reason and amounts |
| Periods and aggregate adherence | `dim_date[full_date]`, year/month/quarter attributes; adherence `measurement_period_start`, `measurement_period_end`, `covered_days`, `days_in_period`, `total_days_supply`, `total_fills`, `gap_days`, `pdc_score`, `adherence_category` |

Natural IDs are for approved bounded review only, not public output; don't
enable patient names, contacts, addresses or policy numbers. Date-key fields
are source YYYYMMDD values, not quantities: set summarization to **None**.
Keep relationship keys as model plumbing, not user-facing identifiers.

The repository's `definition/relationships.tmdl` establishes medication-to-fill,
patient-to-fill and date-to-fill relationships. Diagnosis dates use an
**inactive** date relationship; claim dates are active, payment dates inactive;
encounter dates are active, discharge dates inactive. Adherence has **no date
relationship**: inspect its own measurement window.

There is **no direct diagnosis-to-encounter, prescription-to-encounter or
claim-to-encounter model relationship**, despite `encounter_key` columns and
descriptive comments. Single-direction dimension relationships don't
automatically propagate a diagnosis filter back through patient to encounters.
Diagnosis-coded patient counts are supported by existing diagnosis measures;
diagnosis-specific readmission rates need a model-owner verified cohort measure
or verified filter propagation. Otherwise report the gap, not invented joins.
No facility dimension/name mapping or eligible-index/linked-stay measure is
present. A `facility_key` or provider `facility_id` is not a verified hospital
name; don't relabel provider departments as hospitals.

## Step 2 - Paste the Analytics instructions

Select **Data agent instructions** in the Fabric agent editor. Compare the
current text, then paste the entire block below into that instructions pane
if applying this approved revision. Use the editor's save/apply control if shown and
read the text back; control labels can vary by Fabric runtime.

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

**Expected result:** the instructions describe governed semantic-model
analytics, including supported bounded rows, and defer ontology path traversal
to the other data agent. Update model Prep for AI as well: agent instructions
alone do not tune model query generation.

### Keep model guidance separate

Business definitions, existing measures and model-specific DAX guidance belong
in **HealthcareDemoHLS > Prep data for AI**, not in a SQL fallback or Studio
prompt. Inspect that model configuration separately; the exact saved text and
complete field selections have not been captured here. The inherited
[Prep for AI reference](HLS_AGENT_PREP_FOR_AI.md) also contains legacy HLS
instructions, so do not paste it wholesale.

The user reports these measure meanings: **Denial Rate** uses all claims as its
denominator; **Collection Rate** is sum paid / sum billed; **Denied Claims**
exists as `CALCULATE([Total Claims], fact_claim[denial_flag]=1)`; **Adherent Rate**
counts Adherent adherence rows / all adherence rows, not distinct patients.
The user also reports correcting month/day sort and setting numeric date-field
summarization to **None**. These reports are not independent model validation;
no proposed longer Prep for AI block is assumed saved.

## Step 3 - Open the Relationship agent and confirm its ontology

1. Return to the workspace and open **HealthcareRelationshipAgent**.
2. In **Explorer**, expand **Ontology > Healthcare_Demo_Ontology_HLS >
   Entity types**.
3. Compare the visible entities below. The shared UI showed grey checked
   controls; do not assume these are individually selectable scope controls.
4. Keep relationship answers grounded in this ontology. Do not replace paths
   with independently constructed joins.

**If this data agent does not exist in your new workspace:** use **+ New Item >
Fabric data agent** and name it **HealthcareRelationshipAgent**. In the
**OneLake catalog** (or **Explorer > + Data source**), select the existing
**Healthcare_Demo_Ontology_HLS** ontology and **Add**. If the ontology isn't
available/supported in that environment, stop and confirm version/access with
its owner; do not create a replacement graph or migrate to force the picker.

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

**Expected result:** the existing ontology is shown as the relationship source.
Entity names alone do not verify edge definitions, direction, graph bindings,
refresh status or executed traversals.

The supplied UI showed **"A newer version of the ontology is available"**.
Treat lifecycle/migration planning separately; do not migrate during setup.
The partial screenshot does not establish the full source inventory or saved/
published parity.

## Step 4 - Paste the Relationship instructions

Select **Data agent instructions**, compare the existing text, and paste this
complete block if applying the baseline. Read back the saved text.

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

**Expected result:** path-based, bounded answers with a default maximum of 10
records, and aggregate/ranking questions deferred to Analytics. The keyword
phrases are supplied intent cues, not a deterministic routing implementation.

<a id="step-5---test-each-specialist-then-confirm-publication"></a>

## Step 5 - Test each data agent, then confirm publication

Use the Fabric agent chat only when testing is authorized:

| Agent | Prompt | What to check |
|---|---|---|
| Analytics | `Which providers have the highest denial rates?` | Concise ranked table, percentages, denied/total volumes and leading provider from the actual governed result |
| Analytics | `Rank recorded chronic diagnosis categories by patients with chronic conditions.` | Actual diagnosis measure; distinct patient-key grain, chronic filter, inactive diagnosis-date relationship handled explicitly |
| Analytics | `Compare total fills and total prescription cost by named medication for the last complete quarter available.` | Actual medication fields, existing measures, active fill-date relationship and explicit quarter |
| Analytics | `For an observed insulin product I select, show up to 10 fill records for the requested review population, including fill dates and days supply.` | Resolve actual product values, preserve filters, minimal IDs, date basis and bound; no diagnosis/treatment advice |
| Analytics | `Compare readmission rates by diagnosis and hospital.` | Report missing cohort propagation/facility mapping unless the live owner has verified support; no improvised join or hospital labels |
| Relationship | `For synthetic patient <known patient ID>, show encounters and treating providers.` | Replace the placeholder with an operator-verified synthetic ID; explain the actual ontology path; at most 10 records unless more requested |

The user reported the original provider-ranking prompt worked. The expanded
scope and new tests have **not** been applied or run against live Fabric here;
no numeric results or successful Relationship traversal are invented. Inspect run steps for
source grounding. A risk score is not a guaranteed outcome and a linked record
is not causal evidence.

Before Studio connection, confirm **both Fabric agents are published**. If an
authorized change needs publication, use the agent editor's **Publish**
control and review the published description. Draft changes are not proof that
the published version changed. Then follow
**[Copilot Studio setup](COPILOT_STUDIO_SETUP_GUIDE.md)**.

## Troubleshooting

| Problem | Check |
|---|---|
| Analytics asks for SQL tables or returns raw joins | Confirm `HealthcareAnalyticsAgent`, semantic-model-only source, selected fields and model Prep for AI; do not use legacy HLS instructions |
| A medication/diagnosis/fill question cannot be answered | Check the four added tables, Prep for AI fields, published version and supported relationships/measures; report any remaining gap, never add SQL to force an answer |
| Relationship returns a rate or financial total | Use Analytics for the aggregate; use Relationship only for connected examples |
| A relationship is missing or results are empty | Inspect actual ontology definitions/bindings with the owner; do not invent an edge or redeploy the ontology |
| An agent is absent from Studio's picker | Confirm publication, same tenant/account and authorized access to the agent and sources |
| Access fails or an item returns 404 | Confirm the intended item with its owner; do not retry identities or endpoints to bypass access |

**Boundaries:** prompt rules and UI selections do not enforce security or PHI
controls. Keep private captures under gitignored `.local\`. Exact source IDs,
full field/edge definitions, graph refresh status and saved/published parity
remain unverified. These are manual setup instructions, not a solution export.

## References

Microsoft Learn checked November 17, 2026:
[Fabric agent creation/editor controls](https://learn.microsoft.com/fabric/data-science/how-to-create-data-agent),
[configuration layers](https://learn.microsoft.com/fabric/data-science/data-agent-configurations),
[Studio tool prerequisites](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-copilot-studio-tool).
For the inherited dual-source agent only, see
[HealthcareHLSAgent foundation reference](HEALTHCARE_HLS_AGENT_GUIDE.md).
