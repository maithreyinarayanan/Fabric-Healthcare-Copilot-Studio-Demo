---
name: readmissions-investigation
description: Investigate observed readmission trends, concentration by supported encounter groups, and bounded cases for quality leaders. Use for trend or drill-down questions before a meeting deck; not clinical prediction, treatment advice, ontology journeys, or payer-denial analysis.
compatibility: Requires separately configured approved Fabric access to published HealthcareAnalyticsAgent and HealthcareDemoHLS; expanded diagnosis fields for recorded cohorts. Packaging does not grant tools or access.
---

# Investigate readmissions

Turn a broad quality question into a focused, evidence-grounded investigation.
Use the approved Analytics source and its governed measures, not SQL fallback,
independent joins or assumed tool names. If the source is unavailable, explain
the missing dependency and offer a labeled structure-only draft without numbers.

## Question

1. Resolve the requested six months or other window against source coverage.
   State exact start/end, encounter versus discharge date basis, observation
   as-of and incomplete months. Don't substitute today's date for data currency.
2. Request `Readmission Rate`, `Total Encounters`, supporting flagged counts
   and monthly breakdowns; include `Avg Length of Stay` if useful. Preserve the
   returned definition, filters and units.
3. The repository measure counts `readmission_flag = 1` / all encounter rows
   in context. A filter to inpatient+emergency changes the denominator; label
   that explicitly. Neither establishes a standard eligible-index 30-day rate.
   Confirm eligible observation, planned flags and index links if requested;
   the model does not supply those by default.

## Focused investigation

4. Check whether an increase actually exists. Compare period counts, rates and
   percentage-point changes; don't average group rates or invent significance.
   Break down by `encounter_type`, `admission_type`, supported patient groups
   or provider attributes with consistent windows and denominators.
5. "Hospital" needs a verified mapping. `fact_encounter[facility_key]` and
   `dim_provider[facility_id]` exist, but no facility dimension/name relationship
   is defined. Report the gap; use a verified alternative label only with its
   limits explicit. Departments are not hospitals.
6. Recorded ICD cohorts use `dim_diagnosis` codes/categories and
   `fact_diagnosis` with existing diagnosis measures. There is no direct
   diagnosis-to-encounter relationship; single-direction patient links don't
   propagate diagnosis filters back to encounters. Do not claim
   diagnosis-specific readmission rates without owner-verified cohort support.
7. When cases are requested, retrieve at most 10 encounter rows by default
   (or the explicit bound), with stable ordering, minimal encounter/patient IDs,
   date, type, admission type, flag and relevant group. Carry **all** aggregate
   population/window/filters into detail. Disclose unsupported filters,
   truncation and small cells. Examples don't establish the denominator.
8. Bounded semantic-model rows belong to Analytics. A connected journey or
   path explanation requires separately configured ontology access; don't
   invent joins or treat presence of keys as a relationship.

## Useful handoff

Return a concise finding, monthly/group table, bounded evidence if requested,
and the next investigation questions. Carry source, exact dates/as-of,
definitions, filters, grain and limitations into any later briefing.
Separate observed outcomes from `Avg Readmission Risk`/risk categories.
No causal attribution, patient certainty, treatment advice or autonomous
clinical/operational actions. Minimize IDs, protect review details, and don't
publish/send them. Human reviewers decide next steps.

Examples: "Are readmissions rising over the last six months?" then "Break that
down by hospital and admission type; pull a few cases from the leading group."
State missing support rather than forcing either answer.
