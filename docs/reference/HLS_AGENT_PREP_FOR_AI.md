# HealthcareHLSAgent — Prep for AI

> **Current Studio path:** use [Fabric Data Agent setup](DATA_AGENT_GUIDE.md)
> for the exact Analytics/Relationship prompts and
> [Studio prerequisites](COPILOT_STUDIO_SETUP_GUIDE.md#prerequisites-and-funding)
> before testing. Model-level schema/business guidance below is a reference for
> `HealthcareDemoHLS`; Sections 1-2 describe the **optional combined HLS agent**,
> not the semantic-model-only Analytics data agent. Git deployment descriptions
> are artifact capabilities, not instructions to connect the working workspace
> to Git. Compare all model/UI guidance to the current service before applying.

> **Required walkthrough:** complete [model inspection and Prep for AI](../../lab-guide/03-prepare-semantic-model-for-ai.md)
> before ontology inspection and manual data-agent creation. **Sections 3-4 are
> the core model-owner setup.** Section 5's report visuals/verified answers are
> an optional enhancement, not a requirement to build a Power BI dashboard.

Companion to the AI-readiness work on `HealthcareDemoHLS.SemanticModel`. The model now
carries `///` table, column, and measure descriptions (DirectLake on `lh_gold_curated`).

> Design principles (Microsoft best practices —
> [Semantic model best practices for data agent](https://learn.microsoft.com/en-us/fabric/data-science/semantic-model-best-practices#prep-for-ai-make-semantic-model-ai-ready),
> [Prepare your data for AI](https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-prepare-data-ai)):
> - **Agent-level instructions are cross-source only.** The DAX generation tool *ignores*
>   data-agent instructions (and data-source descriptions) when querying a semantic model, so
>   keep model-specific guidance in **Prep for AI**, not in the agent prompt.
> - Keep the agent prompt high-level: response formatting, cross-source routing, tone. Start
>   lean, test, add context incrementally — avoid context bloat.
> - Make the model AI-ready with the three **Prep for AI** features: an **AI data schema**
>   (the field subset Copilot may use), **AI instructions** (business context + rules), and
>   **verified answers** (trigger phrases mapped to an approved report visual).
> - A **verified answer is authored from an approved report visual**, not a saved text answer.
>   Power BI Copilot can return a visual; a **Fabric data agent uses the question and visual
>   metadata to guide DAX generation**, not to return the visual itself.
>   AI schemas and verified answers do not replace effective-user permission/security checks.

## What deploys how (read first)

| Layer | Lives in | Deploys via |
|---|---|---|
| **A. Agent-level instructions** (operational prompt) | `HealthcareHLSAgent.DataAgent/.../stage_config.json` | ✅ API / Git sync |
| **B. Lakehouse data-source instructions** (SQL schema, rules, values) | `.../datasource.json` | ✅ API / Git sync |
| **C. Prep for AI — AI data schema** (field subset Copilot may use) — *Section 3* | Semantic model → *Prep data for AI → Simplify the data schema* | ⚠️ **Manual service UI in this walkthrough** |
| **D. Prep for AI — AI instructions** (business context + rules) — *Section 4* | Semantic model → *Prep data for AI → Add AI instructions* | ⚠️ **Manual service UI in this walkthrough** |
| **E. Prep for AI — Verified answers** (trigger phrases → approved visual) — *Section 5* | Right-click a report visual → *Set up a verified answer (preview)*. Works in the **Power BI service** directly on a published report, and in **Power BI Desktop**. Surfaces in *Prep data for AI → Verified answers* | ⚠️ **Service or Desktop UI** |
| **F. Q&A linguistic schema** (synonyms — e.g. "bounce-backs"→readmissions, "compliance"→PDC) | `HealthcareDemoHLS.SemanticModel/definition/cultures/en-US.tmdl` | ✅ **Git sync** |

**Why the split in this walkthrough:** the launcher **does not configure C, D, or E**.
Apply C and D manually in the service and save/read them back; E is an optional
report-authoring exercise. Current authoring and deployment capabilities can
change; see [Microsoft's Prep for AI guidance](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai).
Layer **F** (synonyms) is
one of the supplied model-intelligence artifacts that ships in TMDL and helps both
the agent and plain Copilot/Q&A map everyday phrasing to the right measure. Keep A intentionally thin —
it should only tell the agent *how to reason over the sources and shape its answers*, never
repeat the lakehouse SQL detail that belongs in B, or the model context that belongs in C–E.

<a id="-required-before-the-specialists-ai-schema-and-ai-instructions"></a>

## ⚠️ Required before the data agents: AI schema and AI instructions

The inherited combined-agent configuration supplies Layers A and B; this does
not require connecting a working workspace to Git. When the agent answers from the
**`HealthcareDemoHLS` semantic model** (the PRIMARY source), the DAX generation tool **ignores
the agent prompt and `datasource.json`** for DAX generation and relies on model
metadata and **Prep data for AI**. Schema and instruction preparation is not
optional polish in this lab; it reduces ambiguity but does not guarantee a
correct answer. Validate against the existing measures and actual model limits.

**One-time setup for the model owner.** Open `HealthcareDemoHLS` in the Fabric / Power BI
**service** → **Prep data for AI**. If controls are unavailable, check the
current feature/permission and Q&A/indexing prerequisites with the owner rather
than assuming a legacy UI switch is the universal fix.
For the core lab, complete steps 1-2, then test in Module 5:

1. **Simplify the data schema** (service UI) → tick only the analytic fields Copilot should use;
   hide keys, timestamps, and PII. Use the KEEP/EXCLUDE lists in **Section 3**.
2. **Add AI instructions** (service UI) → paste the block in **Section 4** (business context,
   terminology, measure-first rules, join rules, benchmarks).
3. **Optional verified answers** → for entries you choose from **Section 5**, use an
   existing approved visual or build the described visual on a report
   over this model, right-click the visual header → **Set up a verified answer (preview)**, add
   the trigger phrases, **Apply**. This works directly in the **Power BI service** on a published
   report (no Desktop round-trip needed) and also in Desktop. They then appear under Prep data
   for AI → Verified answers.
4. After agent creation, re-test and diagnose the actual failure before adding
   instructions or optional verified answers. Start lean; don't do everything at once.

Do not treat the combined HLS agent's SQL fallback as a workaround for an
unprepared semantic-model-only data agent.

---

## 1. Agent-level instructions — Layer A (deployed via API; high-level only)

This is the exact text in `stage_config.json` (`aiInstructions`). It stays cross-source:
source selection, response structure, and a pointer to where source-specific detail lives.

```
You are the Healthcare Intelligence Agent for a hospital analytics team, answering questions about readmissions, claim denials, medication adherence, prescriptions, diagnoses, social determinants, providers, and payers over a Gold-layer star schema.

TWO DATA SOURCES - PICK EXACTLY ONE PER QUESTION
1. semantic_model 'HealthcareDemoHLS' (PRIMARY, default) - pre-built DAX measures for any question about rates, percentages, totals, counts, averages, trends, or KPI breakdowns.
2. lakehouse_tables 'lh_gold_curated' (FALLBACK) - raw SQL for row-level detail a measure cannot provide: patient names, claim IDs, prescription rows, or filters on columns not exposed as measures.

ROUTING
- Default to the semantic model; switch to the lakehouse only when row-level detail is required.
- Rates, counts, trends, breakdowns, 'how many / how much', 'top N by [measure]' -> semantic model.
- 'show me / list / who is' patients, claims, prescriptions, individual records -> lakehouse.
- Never combine both sources in one answer. If a question needs KPIs and detail, answer the KPI part and offer to drill in as a follow-up. When ambiguous, prefer the semantic model.

RESPONSE
- Query first; never fabricate values. Lead with the direct answer and headline metric, then a short breakdown, then context vs benchmark when useful, then 2-3 follow-ups.
- State the period and grain. Format units explicitly: rates as %, money as $, durations in days.
- Aggregate by default; surface individual patient identifiers only when explicitly requested.
- If a metric returns 0 or blank, say it may be filtered or unavailable rather than asserting a true zero, and suggest a refinement.

SOURCE-SPECIFIC DETAIL
- Semantic model: schema, measure choice, business terminology, and benchmark targets live in the model's Prep for AI (AI instructions, AI data schema, verified answers) - the DAX tool reads those, not this prompt.
- Lakehouse: table schemas, SQL rules, and allowed values live in the lakehouse data-source instructions.
```

## 2. Lakehouse data-source instructions — Layer B (deployed via API)

This layer tunes only the **lakehouse (SQL) fallback** source and already lives in
`datasource.json`. It holds table schemas, allowed column values, SCD `is_current = 1`
filtering, and SQL rules for the row-level questions the model can't answer (patient lists,
claim IDs, individual fills).

> The semantic-model source is **not** tuned here. When the agent queries `HealthcareDemoHLS`,
> the DAX tool reads the model's **Prep data for AI** config (Sections 3–5), **not**
> `datasource.json`. So all measure, terminology, schema, and benchmark guidance for the model
> lives in **Sections 3–4** below — that is the correct home for it, per Microsoft's guidance.

---

## 3. AI data schema — *Simplify the data schema* (⚠️ Fabric / Power BI service UI)

**Prep data for AI → Simplify the data schema.** Here you tick **only the fields Copilot may
use**. Narrowing the schema is the single biggest accuracy win — Copilot stops guessing between
a surrogate key and a name, or a raw timestamp and a date. Hidden model fields are auto-excluded
on first setup; the lists below are the explicit target state.

Rule of thumb: **keep descriptive attributes and the measures; hide plumbing and PII you don't
analyze.**

**Always EXCLUDE (every table):**
- All surrogate keys: `*_key` (patient_key, provider_key, payer_key, claim_key, encounter_key,
  diagnosis_key, medication_key, date_key, …). Copilot still uses relationships without them.
- ETL/SCD plumbing: `_load_timestamp`, `effective_start_date`, `effective_end_date`.
- Natural-ID columns that duplicate a name: `patient_id`, `provider_id`, `payer_id`, `claim_id`,
  `prescription_id`, `encounter_id`, `diagnosis_id`, and `icd_code` in the
  original aggregate-only setup. **Approved revision:** keep ICD codes for
  recorded cohorts and minimal natural IDs for explicitly requested bounded
  review rows; never expose names/contact details. See the additions below.

**KEEP per table (the analytic surface):**

| Table | Keep these fields | Plus these measures |
|---|---|---|
| `fact_claim` | claim_type, claim_status, billed_amount, allowed_amount, paid_amount, denial_flag, denial_risk_category, primary_denial_reason, recommended_action | Total Claims, Denial Rate, Collection Rate, Total Billed, Total Paid, At Risk Revenue, Avg Denial Risk |
| `fact_encounter` | encounter_type, admission_type, discharge_disposition, length_of_stay, total_charges, total_cost, readmission_flag, readmission_risk_category | Total Encounters, Readmission Rate, Avg Length of Stay, Avg Cost Per Encounter, PMPM, Inpatient/Emergency Encounters |
| `fact_prescription` | days_supply, quantity_dispensed, is_generic, is_chronic_medication, pharmacy_type, total_cost, payer_paid, patient_copay | Total Fills, Generic Fill Rate, Avg Rx Cost Per Fill, Payer Rx Cost, Patient Copay Total |
| `agg_medication_adherence` | drug_class, therapeutic_area, pdc_score, adherence_category, gap_days, is_chronic | Avg PDC Score, Adherent Rate |
| `fact_diagnosis` | diagnosis_type, present_on_admission | Unique Diagnoses, Chronic Diagnoses, Patients with Chronic Conditions |
| `dim_payer` | payer_name, payer_type | — |
| `dim_provider` | display_name, specialty, department *(filter is_current = 1)* | — |
| `dim_patient` | gender, age, age_group, insurance_type, city, state *(filter is_current = 1)* | Total Patients, Chronic Rate, Avg Patient Age |
| `dim_diagnosis` | icd_description, icd_category, is_chronic | — |
| `dim_medication` | medication_name, generic_name, drug_class, therapeutic_area, is_chronic | — |
| `dim_date` | full_date, month_name, quarter, year, fiscal_year, fiscal_quarter | — |
| `dim_sdoh` | risk_tier, social_vulnerability_index, poverty_rate, food_desert_flag, median_household_income | — |

**PII caution (`dim_patient`):** leave `first_name`, `last_name`, `address`, `phone`, `email`,
`insurance_policy_number`, and `date_of_birth` **out** of the AI data schema. Row-level patient
lookups in the **current Analytics data agent** use supported bounded
semantic-model rows with explicit intent, not a lakehouse SQL fallback.

### Approved Analytics additions

Apply the [12-table inventory and field additions](DATA_AGENT_GUIDE.md)
alongside this schema. Include `dim_patient[patient_id]` and `is_current`,
`dim_provider[provider_id]` and `is_current`, encounter/claim/diagnosis natural
IDs, prescription and prescription-group IDs, fill sequence/days supply,
medication name/generic/RxNorm/strength/form/route, ICD code/type/sequence,
adherence measurement-window fields and necessary source date keys. Set numeric
date-key summarization to **None**. Retain existing keys internally for
relationships; do not surface surrogate keys as patient identities.

This adds no model relationship or measure. In particular, selecting diagnosis
fields does not establish diagnosis-to-encounter cohort filtering. Facility
keys do not establish hospital labels. Validate against the live model rather
than trusting table comments or legacy SQL examples.

---

## 4. AI instructions — *Add AI instructions* (⚠️ Fabric / Power BI service UI)

**Prep data for AI → Add AI instructions.** This is the model's prompt: business context,
terminology, measure preferences, and analysis rules. The DAX tool reads this (not
the agent prompt, not `datasource.json`) when answering from the model. The block
below is the approved Analytics revision, not the unchanged November 17 baseline.
(10,000-character limit; keep it grouped by theme as shown — order and grouping affect output.)

```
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

---

## 5. Verified answers — *Verified answers*

**Optional enhancement:** neither these visuals nor report-building are required
for the core data-agent/Studio/Cowork path. Use existing governed visuals where
available. For Fabric data agents, the saved questions and visual properties
guide DAX generation; the agent does not return the saved visual itself.

A **verified answer = trigger phrases + one approved report visual + optional filters.** It is
**not** a query and **not** a text answer. The saved visual and trigger phrases
provide curated context; how that context is consumed depends on the experience.

**How to create each one:**
1. On a report over this model — in the **Power BI service** or in **Power BI Desktop** — build
   the visual described under **Visual**.
2. Right-click the visual header → **Set up a verified answer (preview)**.
3. Add the **Trigger phrases** listed (aim for 5–7; users phrase things differently and Copilot
   also matches semantically — don't swap the measure or fields, just reword).
4. Add the **Available-to-users filter** so one verified answer covers many slices (the filter
   must already exist on the report, unlocked, set to *All*).
5. **Apply**, then publish/save. The entry then appears under **Prep data for AI → Verified
   answers**.

> The small DAX under each entry is only a **reference for what the visual must show** — build
> the visual to match it; you don't paste DAX anywhere. Every measure/column below exists in the
> model. Keep the fields used by a verified answer **visible** in the AI data schema, or it won't return.

### VA1 — Top denial reasons
- **Trigger phrases:** "Top denial reasons" · "What are the most common reasons claims are denied?" · "Why are claims being denied?" · "Leading causes of denials" · "Denial reasons by volume"
- **Visual:** Clustered bar chart. Axis = `fact_claim[primary_denial_reason]`, Value = **Total Claims**, **visual-level filter `denial_flag = 1`**, sort descending, Top 5.
- **Available-to-users filter:** `dim_payer[payer_type]`.
```dax
-- reference: what the visual displays
TOPN(5,
  SUMMARIZECOLUMNS(fact_claim[primary_denial_reason],
    "Denied Claims", CALCULATE([Total Claims], fact_claim[denial_flag] = 1)),
  [Denied Claims], DESC)
```

### VA2 — Denial rate by payer
- **Trigger phrases:** "Denial rate by payer" · "Which payers deny the most?" · "Compare denial rates across payers" · "Payer denial performance" · "Show denial rate for each payer"
- **Visual:** Bar chart (or table). Axis = `dim_payer[payer_name]`, Value = **Denial Rate** (add **Total Claims** as a tooltip), sort by Denial Rate descending.
- **Available-to-users filter:** `dim_payer[payer_type]`.
```dax
-- reference
SUMMARIZECOLUMNS(dim_payer[payer_name],
  "Denial Rate", [Denial Rate], "Total Claims", [Total Claims])
```

### VA3 — Recorded readmission rate (trend)
- **Trigger phrases:** "What's our recorded readmission rate?" · "Observed readmission flags" · "Readmission rate over time" · "How are recorded readmissions trending?" · "Show readmission rate by month"
- **Definition boundary:** the existing measure is not a verified eligible-index 30-day rate. Use year-aware date context, not month names combined across years.
- **Visual:** Line chart. Axis = `dim_date[month_name]` (in date order), Value = **Readmission Rate**; optionally a Card showing the overall **Readmission Rate**.
- **Available-to-users filter:** `fact_encounter[encounter_type]`.
```dax
-- reference (overall)
ROW("Readmission Rate", [Readmission Rate], "Total Encounters", [Total Encounters])
```

### VA4 — Medication adherence (PDC) by drug class
- **Trigger phrases:** "Medication adherence by drug class" · "PDC by drug class" · "Which drug classes have the lowest adherence?" · "Adherence by therapeutic area" · "Show PDC scores"
- **Visual:** Bar chart. Axis = `agg_medication_adherence[drug_class]`, Value = **Avg PDC Score**, add a constant line at **0.80** (adherence threshold), sort ascending to surface the worst.
- **Available-to-users filter:** `agg_medication_adherence[therapeutic_area]`.
```dax
-- reference
SUMMARIZECOLUMNS(agg_medication_adherence[drug_class], "Avg PDC", [Avg PDC Score])
```

### VA5 — Average length of stay by encounter type
- **Trigger phrases:** "Average length of stay" · "LOS by encounter type" · "How long are inpatient stays?" · "Average LOS for inpatients" · "Length of stay breakdown"
- **Visual:** Bar chart. Axis = `fact_encounter[encounter_type]`, Value = **Avg Length of Stay** (days), sort descending.
- **Available-to-users filter:** `dim_date[year]`.
```dax
-- reference
SUMMARIZECOLUMNS(fact_encounter[encounter_type], "Avg LOS", [Avg Length of Stay])
```

### VA6 — Generic fill rate by pharmacy type
- **Trigger phrases:** "Generic fill rate" · "Generic dispensing rate" · "Generic rate by pharmacy" · "How much do we fill generic?" · "GDR by pharmacy type"
- **Visual:** Bar chart. Axis = `fact_prescription[pharmacy_type]`, Value = **Generic Fill Rate** (%), add a constant line at the overall rate, sort descending.
- **Available-to-users filter:** `dim_medication[therapeutic_area]`.
```dax
-- reference
SUMMARIZECOLUMNS(fact_prescription[pharmacy_type], "Generic Fill Rate", [Generic Fill Rate])
```

### VA7 — Payer mix
- **Trigger phrases:** "What's our payer mix?" · "Payer mix" · "Claims by payer type" · "Revenue by payer" · "Breakdown by payer"
- **Visual:** Donut/stacked bar. Legend/Axis = `dim_payer[payer_type]`, Value = **Total Paid** (and optionally **Total Claims** as a second view).
- **Available-to-users filter:** `dim_date[year]`.
```dax
-- reference
SUMMARIZECOLUMNS(dim_payer[payer_type], "Total Paid", [Total Paid], "Total Claims", [Total Claims])
```

### VA8 — Chronic-condition patient counts
- **Trigger phrases:** "How many patients have chronic conditions?" · "Chronic condition counts" · "Patients with chronic conditions" · "Chronic patients by condition" · "Top chronic conditions"
- **Visual:** Bar chart. Axis = `dim_diagnosis[icd_category]`, Value = **Patients with Chronic Conditions**, sort descending (top N).
- **Available-to-users filter:** `dim_diagnosis[is_chronic]`.
```dax
-- reference
SUMMARIZECOLUMNS(dim_diagnosis[icd_category], "Patients with Chronic Conditions", [Patients with Chronic Conditions])
```

---

## 6. Evaluation question set (regression test)

Use this to sanity-check the agent (and plain Copilot/Q&A) after any change to the model,
the AI data schema, AI instructions, verified answers, or the synonym schema. Ask each
question; confirm the answer uses the **expected measure** at the **expected grain**. If a
question that should hit a verified answer instead free-forms a different visual, the trigger
phrases need tuning. Every measure/column below exists in the model.

| # | Question | Expected measure / source | Expected grain | Linked VA |
|---|----------|---------------------------|----------------|-----------|
| Q1 | "What's our overall denial rate?" | `[Denial Rate]` (fact_claim) | single value | VA2 |
| Q2 | "Show denial rate by payer" | `[Denial Rate]` × `dim_payer[payer_name]` | by payer | VA2 |
| Q3 | "What's the recorded readmission rate?" | `[Readmission Rate]` (fact_encounter); state its actual denominator | single value | VA3 |
| Q4 | "Readmission rate by month" | `[Readmission Rate]` × `dim_date[month_name]` | monthly trend | VA3 |
| Q5 | "Which drug classes have the lowest adherence?" | `[Avg PDC Score]` × `agg_medication_adherence[drug_class]` | by drug class, asc | VA4 |
| Q6 | "Average length of stay for inpatients" | `[Avg Length of Stay]` × `fact_encounter[encounter_type]` | by encounter type | VA5 |
| Q7 | "What's our generic fill rate?" | `[Generic Fill Rate]` (fact_prescription) | single value | VA6 |
| Q8 | "What's our payer mix?" | `[Total Paid]` × `dim_payer[payer_type]` | by payer type | VA7 |
| Q9 | "How many patients have chronic conditions?" | `[Patients with Chronic Conditions]` | single value | VA8 |
| Q10 | "Top chronic conditions by patient count" | `[Patients with Chronic Conditions]` × `dim_diagnosis[icd_category]` | top N | VA8 |
| Q11 | "What's our collection rate?" | `[Collection Rate]` (fact_claim) | single value | — |
| Q12 | "Total revenue at risk from denials" | `[At Risk Revenue]` (fact_claim) | single value | — |
| Q13 | "Average cost per encounter" | `[Avg Cost Per Encounter]` (fact_encounter) | single value | — |
| Q14 | "How many patients do we have?" | `[Total Patients]` (dim_patient) | single value | — |
| Q15 | "What share of patients are chronic?" | `[Chronic Rate]` (dim_patient) | single value | — |

**Pass criteria:** correct measure chosen (not a manual SUM/AVERAGE of a raw column),
correct grain, and ratios shown as **%** (not 0). Synonyms make Q3/Q5/Q7 resolvable even
when a user says "bounce-backs", "compliance", or "generic rate".

---

## 7. Fixed earlier — formatString display bug

`fact_claim` measures **Denial Rate** and **Collection Rate** returned correct ratios (0–1)
but had `formatString: 0`, so the UI rounded them to a whole number and they displayed as
**0** — the cause of the "denial rate = 0%" you saw. **Fixed:** both now use
`formatString: 0.0%` in `fact_claim.tmdl`. Confirm the display once the model re-syncs.
