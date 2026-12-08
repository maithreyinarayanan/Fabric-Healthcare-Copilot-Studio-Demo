# Module 3: Prepare the semantic model for AI

- **Outcome:** a trusted model baseline and saved **AI schema and instructions**.
- **Who:** Fabric/model owner, with the Copilot builder reviewing scope.
- **Before:** complete the foundation checks in [Module 1](01-deploy-fabric.md); Module 2 is optional. Reuse **HealthcareDemoHLS**, not a new model.

**Required here:** confirm the model source, save the AI schema and
instructions, and choose comparison questions. The expandable model tour is
for readers who want more detail; you do not need to rebuild the model or
author a report.

> [!IMPORTANT]
> **You do not build a semantic model or dashboard from scratch in this path.**
> Launcher **Cell 8** creates the Direct Lake model from the repository's TMDL,
> patches its source binding, and requires refresh success. Optional **Cell 8b**
> imports/rebinds the prebuilt report only with `DEPLOY_REPORT=True`. Inspect the actual results; a final notebook message
> alone does not establish success.

## 1. Inspect the deployed model

Open **HealthcareDemoHLS** in the Fabric / Power BI service with its owner:

- Confirm it uses your `lh_gold_curated` source and refreshed successfully.
- Confirm a governed measure returns a result you can compare with source data.
- Continue to **Section 2** to save Prep for AI.

**You should see:** a working model over your Gold data. **If not:** resolve
the source or refresh failure with the owner before preparing it for AI.

<details>
<summary>Optional: understand the model, measures and relationships</summary>

Use this tour if you want to learn how the model interprets the healthcare data.

| Inspect | What to establish |
|---|---|
| **Source and refresh** | The model uses the intended `lh_gold_curated` SQL endpoint and its tables contain the expected data |
| **Grain** | Claims, encounters, diagnoses, prescription fills, and adherence windows are different facts, not interchangeable patient counts |
| **Measures** | Rates, totals, averages, and costs use existing governed measures and their actual denominators |
| **Relationships** | Check direction, cardinality, active/inactive date paths, and any disconnected tables against the saved model |
| **Descriptions and terminology** | Read table, column, and measure descriptions; check synonyms and whether descriptions explain meaning rather than repeat a name |
| **Dates and formats** | Use real date fields and year-aware periods; currency, percentages, and days have the intended formats; identifier/date-key columns are not summed |
| **Access** | Intended users have approved access; model permissions and any RLS/OLS are separate from prompt or AI-schema choices |

The [repository model definition](../workspace/HealthcareDemoHLS.SemanticModel/definition)
contains the source TMDL, descriptions, measures, relationships, and synonym
schema. Compare it to the deployed model; repository metadata is not proof of
current live configuration.

**You should see:** the intended Gold source, usable measure results and
understood grain/date relationships. **If not:** inspect the source/refresh
with the owner before editing AI preparation; do not recreate the model.

**Important limits for this demo:** there is no direct diagnosis-to-encounter,
prescription-to-encounter, or claim-to-encounter model relationship. Diagnosis
dates use an inactive relationship; adherence uses its own measurement window.
A facility key is not a verified hospital-name mapping. The complete
setup below includes the intended fields, measures, and relationship limits;
you do not need a separate reference guide to configure this model.

</details>

## 2. Configure the AI data schema

This is **manual model-owner preparation**, not something the launcher performs.
For this Direct Lake walkthrough, use the **Power BI service**.

1. Select **HealthcareDemoHLS > Prep data for AI**.
2. Open **Simplify the data schema**.
3. Configure the **12 tables** below. Expand each table and keep the listed
   analytical fields and measures, including their required dependencies.
   Leave **`agg_readmission_by_date` unselected** for this target.
4. Apply the exclusions and date/relationship checks below.
5. **Apply/save**, reopen, and check the saved selection. In Module 5, match
   the agent's table selection to this scope; selecting tables in the agent
   does not replace this model-level column/measure preparation.

### Fields to keep

These are the target selections for this lab, not a capture of your live model.
Names below come from the supplied model; resolve any deployment differences
with its owner rather than substituting a similar-looking field.

| Selected table | Analytical fields to keep |
|---|---|
| `fact_claim` | `claim_id`, `claim_date_key`, `payment_date_key`, `claim_type`, `claim_status`, `billed_amount`, `allowed_amount`, `paid_amount`, `denial_flag`, `denial_risk_category`, `primary_denial_reason`, `recommended_action` |
| `fact_encounter` | `encounter_id`, `encounter_date_key`, `discharge_date_key`, `encounter_type`, `admission_type`, `discharge_disposition`, `length_of_stay`, `total_charges`, `total_cost`, `readmission_flag`, `readmission_risk_category` |
| `fact_prescription` | `prescription_id`, `prescription_group_id`, `fill_date_key`, `fill_number`, `days_supply`, `quantity_dispensed`, `refills_authorized`, `is_generic`, `is_chronic_medication`, `pharmacy_type`, `total_cost`, `payer_paid`, `patient_copay` |
| `agg_medication_adherence` | `drug_class`, `therapeutic_area`, `measurement_period_start`, `measurement_period_end`, `total_fills`, `total_days_supply`, `days_in_period`, `covered_days`, `pdc_score`, `adherence_category`, `gap_days`, `is_chronic` |
| `fact_diagnosis` | `diagnosis_id`, `icd_code`, `diagnosis_date_key`, `diagnosis_sequence`, `diagnosis_type`, `present_on_admission` |
| `dim_payer` | `payer_name`, `payer_type` |
| `dim_provider` | `provider_id`, `display_name`, `specialty`, `department`, `is_current` |
| `dim_patient` | `patient_id`, `gender`, `age`, `age_group`, `insurance_type`, `city`, `state`, `is_current` |
| `dim_diagnosis` | `icd_code`, `icd_description`, `icd_category`, `is_chronic` |
| `dim_medication` | `medication_name`, `generic_name`, `rxnorm_code`, `drug_class`, `therapeutic_area`, `strength`, `form`, `route`, `is_chronic` |
| `dim_date` | `full_date`, `month_number`, `month_name`, `quarter`, `year`, `fiscal_year`, `fiscal_quarter` |
| `dim_sdoh` | `risk_tier`, `social_vulnerability_index`, `poverty_rate`, `food_desert_flag`, `median_household_income` |

### Governed measures to keep

Use the **existing measures**, not new calculations created just for this lab.
Keep their dependencies available even if a dependency is not a display field.

| Model table | Measures |
|---|---|
| `fact_claim` | `Total Claims`, `Denial Rate`, `Collection Rate`, `Total Billed`, `Total Paid`, `At Risk Revenue`, `Avg Denial Risk` |
| `fact_encounter` | `Total Encounters`, `Readmission Rate`, `Avg Length of Stay`, `Avg Cost Per Encounter`, `PMPM`, `Total Charges`, `YoY Charge Growth`, `Inpatient Encounters`, `Emergency Encounters` |
| `fact_prescription` | `Total Fills`, `Total Rx Cost`, `Generic Fill Rate`, `Avg Rx Cost Per Fill`, `Payer Rx Cost`, `Patient Copay Total` |
| `agg_medication_adherence` | `Avg PDC Score`, `Adherent Rate` |
| `fact_diagnosis` | `Unique Diagnoses`, `Chronic Diagnoses`, `Patients with Chronic Conditions` |
| `dim_patient` | `Total Patients`, `Chronic Rate`, `Avg Patient Age` |

### Exclusions and relationship checks

- **Patient privacy:** leave `first_name`, `last_name`, `date_of_birth`,
  `address`, `phone`, `email`, and `insurance_policy_number` out of the AI
  schema. Minimal natural IDs are for explicitly requested bounded review,
  not public output. These selections are not a security boundary.
- **Internal plumbing:** keep surrogate relationship keys, `_load_timestamp`,
  and SCD effective dates out of the user-facing analytical surface.
  Do not delete keys, dependencies, or relationships from the model.
- **Identifiers and dates:** set numeric date-key summarization to **None**.
  Date keys are YYYYMMDD identifiers, not quantities. Use `full_date` and
  year-aware periods; check that month names sort by `month_number`.
- **Current entities:** use `is_current = 1` for patient/provider comparisons.
  Do not count SCD versions as distinct longitudinal people.
- **Active date paths:** encounter, claim, and fill dates are active;
  discharge, payment, and diagnosis dates are inactive. An ordinary date
  filter does not activate an inactive relationship.
- **Adherence windows:** there is no adherence-to-`dim_date` relationship.
  Use `measurement_period_start` / `measurement_period_end`; adherence rows
  are not distinct patients, and dispensing does not establish ingestion.
- **Cross-fact limits:** there is no direct diagnosis-to-encounter,
  prescription-to-encounter, or claim-to-encounter relationship.
  Shared `encounter_key` columns do not create one. Single-direction patient
  relationships do not automatically propagate a diagnosis filter to encounters.
  Diagnosis-specific readmission rates require owner-verified cohort logic.
- **Missing definitions:** no verified hospital-name mapping or eligible-index
  30-day linked-stay measure is supplied. Do not invent these from facility
  keys, departments, or recorded readmission flags.

![Microsoft Learn example of Prep data for AI with schema, verified answers, and AI instructions controls](../docs/images/prep-ai-schema.png)

*Reference screenshot: [Microsoft Learn, Semantic model best practices for data agent](https://learn.microsoft.com/fabric/data-science/semantic-model-best-practices#ai-data-schemas).
The pictured retail model illustrates the controls, **not** this demo's
healthcare field selections. Use the tables and checks above.*

If the UI is unavailable or greyed out, have the owner check current feature,
tenant, permission, and Q&A/indexing prerequisites in Microsoft's guidance.
Do not substitute a different model or enable broader access to bypass the gate.

## 3. Add model-level AI instructions

1. In **Prep data for AI**, open **Add AI instructions**.
2. Paste the **entire block below** into that editor. Copy the block's text,
   not the surrounding lab instructions.
3. Check business vocabulary, measure-first rules, period and cohort limits,
   privacy boundaries, and unsupported-question behavior against the model.
4. **Apply/save** and read back the saved text. Allow for service propagation.

```text
BUSINESS CONTEXT
You answer for a hospital analytics team over a Gold-layer star schema covering claim denials, encounters and readmissions, prescriptions and medication adherence, diagnoses, social determinants, providers, and payers. Audiences are clinical and revenue-cycle leaders. Lower denial rate, lower readmission rate, higher collection rate, and higher medication adherence are positive.

TERMINOLOGY (map how users speak to the model)
- "denials" / "denied claims" = fact_claim where denial_flag = 1; the reason is primary_denial_reason (blank when not denied).
- "denial rate" = the [Denial Rate] measure (0-1 ratio shown as %). Never recompute it.
- "collection rate" = [Collection Rate]. "at-risk revenue" = [At Risk Revenue].
- "readmission" / "bounce-back" = recorded fact_encounter[readmission_flag] = 1; use [Readmission Rate], flagged rows / ALL encounter rows in context. This is not a verified eligible-index 30-day measure. Inpatient+Emergency and all-encounter denominators differ; never silently substitute one. Eligible windows, planned flags and index-stay links require separate evidence.
- "adherence" / "PDC" / "compliance" = agg_medication_adherence; adherent means pdc_score >= 0.80; use [Avg PDC Score] and [Adherent Rate]; adherence_category is the bucket.
- "LOS" = [Avg Length of Stay] (days). "PMPM" = [PMPM]. "generic rate" = [Generic Fill Rate].
- "chronic" = is_chronic = 1 on dim_diagnosis / dim_medication / agg_medication_adherence.

MEASURE-FIRST RULE
For any rate, count, total, average, trend, or breakdown, use the model's existing measures instead of re-deriving math:
- Denials & revenue (fact_claim): Total Claims, Denial Rate, Collection Rate, Total Billed, Total Paid, At Risk Revenue, Avg Denial Risk.
- Encounters & readmissions (fact_encounter): Total Encounters, Readmission Rate, Avg Length of Stay, Avg Cost Per Encounter, PMPM, Total Charges, YoY Charge Growth, Inpatient Encounters, Emergency Encounters.
- Pharmacy (fact_prescription): Total Fills, Total Rx Cost, Generic Fill Rate, Avg Rx Cost Per Fill, Payer Rx Cost, Patient Copay Total.
- Adherence (agg_medication_adherence): Avg PDC Score, Adherent Rate.
- Diagnoses (fact_diagnosis): Unique Diagnoses, Chronic Diagnoses, Patients with Chronic Conditions.
- Patients (dim_patient): Total Patients, Chronic Rate, Avg Patient Age.

WHERE THE FACTS LIVE
- Denials/financials -> fact_claim. Encounters/readmissions/cost/LOS -> fact_encounter.
- Pharmacy fills/cost -> fact_prescription. Medication adherence (PDC) -> agg_medication_adherence (already aggregated). Diagnoses -> fact_diagnosis + dim_diagnosis.

GROUP-BY / JOIN RULES
- Group by the descriptive dimension attribute, never a *_key column:
  payer -> dim_payer[payer_name] or [payer_type]; provider -> dim_provider[display_name] or [specialty];
  date/trend -> dim_date[month_name] / [year]; diagnosis -> dim_diagnosis[icd_description] / [icd_category];
  community/SDOH -> dim_sdoh[risk_tier] (join on zip_code).
- For provider and patient (Type-2 SCD), always filter is_current = 1 so each entity counts once.
- agg_* tables are pre-aggregated; never also sum the matching fact table for the same metric (avoids double counting).
- Use only defined model relationships. The repository has no direct diagnosis-to-encounter, prescription-to-encounter or claim-to-encounter relationship. A shared encounter_key column is not evidence of filter propagation. Diagnosis filters do not automatically flow back through single-direction patient relationships to encounters; use only an owner-verified cohort measure/filter or report the gap.
- Patients with Chronic Conditions counts distinct fact_diagnosis patient keys, not diagnosis rows or necessarily distinct longitudinal people across SCD versions. Unique Diagnoses counts distinct diagnosis keys, not patient prevalence. State the returned grain.
- No facility dimension/name mapping is defined. Do not invent hospital names or equate department/provider with hospital.

DATE AND FILL EVIDENCE
- Encounter dates, claim dates and fill dates have active dim_date relationships. Discharge, payment and diagnosis dates have inactive relationships; use verified measures/explicit date treatment for those bases, never assume a date filter activates them.
- Adherence has no dim_date relationship. Report measurement_period_start/end and adherence-row grain; Adherent Rate counts Adherent rows / all adherence rows, not distinct patients or observed ingestion.
- Named medication analysis uses dim_medication with fact_prescription through the defined medication relationship. Resolve actual medication/class values and strength/form/route before grouping; prescription_group_id and fill_number aid review but do not prove complete orders or all fills.
- Estimated coverage is [fill date, fill date + valid days_supply), with an exclusive end. If deriving gaps from verified fill rows, state overlap/stockpiling rules and observation as-of; distinguish closed inter-fill gaps from open gaps. Missing supply, duplicates, switching, discontinuation and incomplete capture must be disclosed. No fill-gap/PDC replacement measure is assumed available.

ANALYSIS RULES
- State the time period and grain in every answer. Format rates as %, money as $, durations in days.
- For "top N", order by the relevant measure descending and return N rows.
- Aggregate by default; only surface individual patient identifiers when explicitly asked.
- If a measure returns 0 or blank, say it may be filtered or unavailable rather than asserting a true zero, and suggest a refinement.
- For approved bounded examples default to at most 10 rows, stable ordering and minimal natural IDs; preserve exact aggregate population, period and status filters, and disclose truncation. A sample cannot establish population totals or identify the globally longest gaps without complete supported evidence.
- Denial Rate is denied / ALL claims in context. A decided-only rate requires verified status membership and a separate label. Collection Rate is paid / billed; denied billed dollars are not realized loss. At Risk Revenue uses High or Medium predicted denial risk, not denial status.
- Do not average subgroup rates or assert statistical significance, causation, treatment need or clinical urgency from these results. Missing support is a gap, not zero.

REVIEW CONTEXT
- Do not invent benchmark targets or describe the demo Quality Score as an accreditation measure. Use only explicitly supplied, applicable benchmarks with their definitions.
- Separate findings, hypotheses and data-quality questions. Human reviewers retain treatment and operational decisions.
```

> [!IMPORTANT]
> **Model instructions and agent instructions are different layers.**
> Microsoft's DAX-generation guidance says semantic-model queries use the
> model's metadata and Prep for AI, not data-agent-level instructions for DAX
> generation. Fix model interpretation here; configure the agent's response
> behavior and supported role later in Module 5.

Do not rerun launcher **Cell 8** to apply AI instructions: it refuses an existing
model rather than deleting/recreating it and discarding manual preparation.
Use approved model editing, not redeployment of a working foundation.

## 4. Prepare the acceptance questions

Before creating an agent, agree on what correct answers mean. For the Revenue
Cycle story, record **Total Patients** as a foundation baseline, then
**Denial Rate** and **Collection Rate** for a known payer/period, including
their denominators and filters. Use an existing
trusted measure result or an owner-approved model query as the comparison
baseline; **building a new report is not required**.

<details>
<summary>Optional: extend the test plan to other healthcare questions</summary>

| Question type | Example to use after agent creation | Inspect now |
|---|---|---|
| **Total** | How many patients are there? | `[Total Patients]`, population and current-row handling |
| **Comparison** | Compare collection rate by payer. | `[Collection Rate]`, financial amounts and payer grain |
| **Observed outcome** | Show recorded readmission rate by encounter type. | `[Readmission Rate]`, flagged versus total encounters; not an eligible-index 30-day rate |
| **Trend** | Show total fills by month for the last complete year available. | `[Total Fills]`, fill-date relationship and year-aware month ordering |
| **Adherence** | Which drug classes have the lowest average PDC? | `[Avg PDC Score]`, chronic scope and actual adherence measurement window |
| **Unsupported cohort** | What is the diagnosis-specific eligible-index 30-day readmission rate? | Missing cohort/linked-stay evidence should be reported, not invented |

**These are the test plan, not completed agent tests.** Run and inspect them
after creating the data agent in Module 5, then retain useful cases for Studio.

</details>

## Optional deep dives, not prerequisites

- **Build or customize Power BI reports:** the
  [full upstream authoring guide](../docs/optional/POWERBI_DASHBOARD_GUIDE.md)
  retains its DAX, page layouts, visuals, and formatting instructions.
- **Create verified answers:** [Prep for AI, Section 5](../docs/reference/HLS_AGENT_PREP_FOR_AI.md#5-verified-answers--verified-answers)
  covers trigger phrases and approved report visuals. These can guide query
  generation, but authoring the visuals is not required for this core lab.
  Fabric data agents use their metadata; they do not return the visual itself.
- **Assess AI readiness more systematically:** the independent
  [Semantic Model AI Readiness Assessment](https://github.com/justinbarry_microsoft/fabric-semantic-model-ai-readiness)
  is relevant for an owner-led review of existing models. It is **read-only,
  optional, and not an official Microsoft certification**. Its metadata findings
  do not prove answer correctness, security, or runtime performance. Follow its
  own access/install instructions only for an explicitly approved scope; the
  lab does not require installing a CLI or running a tenant-wide scan.

The assessment's useful review pattern is **structure → business meaning →
AI preparation → evidence gaps → runtime validation**. Use
[Microsoft's semantic-model guidance](https://learn.microsoft.com/fabric/data-science/semantic-model-best-practices)
and [Prep data for AI guidance](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai)
as the product references. No new measure or relationship is silently added by
an assessment or by editing a prompt.

## You should see

The existing model is usable; **AI schema and AI instructions are saved**;
and you have a comparison baseline and test questions. A report, a readiness
score, or a checkbox alone does not establish this.

**If not:** reopen **Prep data for AI** and check saved selections/instructions
with the owner. For missing controls or access, use
[model troubleshooting](../docs/reference/TROUBLESHOOTING.md), not extra source
permissions or a new model as a workaround.

**Next inspect the ontology.** Create the two data agents only after both
source-readiness checkpoints pass.

[Back: deploy and verify](01-deploy-fabric.md) | **[Continue: Module 4 - ontology](04-ontology-and-relationships.md)**
