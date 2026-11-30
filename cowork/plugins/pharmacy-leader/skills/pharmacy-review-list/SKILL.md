---
name: pharmacy-review-list
description: Build an editable pharmacy review workbook from verified medication-coverage and fill-history investigation, with review rationale and reconciled tabs. Use for a pharmacy team review list; not clinical triage, prescribing, a generic spreadsheet, or claims-denial briefing.
compatibility: Requires approved published HealthcareAnalyticsAgent and HealthcareDemoHLS medication/fill/adherence evidence plus native host Excel capabilities. No document engine, tools, or access are bundled.
---

# Prepare the pharmacy review workbook

Create a fresh editable Excel artifact with the host's native workbook tools,
not a bundled engine or sample patient report. Resolve medication and
observation period from verified evidence; no fixed month, patient or result.

## Confirm evidence before creating a list

Use separately configured approved `HealthcareAnalyticsAgent` /
`HealthcareDemoHLS` with `dim_medication`, `fact_prescription`,
`agg_medication_adherence` and required patient/date fields. Packaging grants
no tools or access. If the source is unavailable, explain the dependency and
offer **structure-only draft, no verified data**; if Excel tools are unavailable,
return verified tables in chat and state no workbook was created.

Confirm actual drug/class/strength/form/route, chronic definition, exact window,
observed as-of, filters, record grain, sorting and bound (default 10 candidates).
Longitudinal histories need enough verified rows for the calculation, including
boundary fills. A truncated sample cannot establish globally longest gaps.
Preserve the exact aggregate population/medication/filters and label boundary
history separately from the analysis window. As-of is an exclusive observation
cutoff; exclude future fills beyond it.
No SQL fallback or invented relationships. Diagnosis fields don't establish
diagnosis-to-fill cohort propagation.

Preserve governed `Adherent Rate`/`Avg PDC Score` separately from derived fill
gaps. Adherence counts measurement-period rows, not distinct patients, and has
no date-table relationship. Fills use active fill-date relationships.

For derived gaps record the explicit **[fill date, fill date + days supply)**
exclusive-end convention and same-product carry-forward stockpiling
(next start = max(fill date, prior end)). Closed gaps end at the next observed
fill; open gaps end at observed as-of. Don't pool products without verified
equivalence. Missing/nonpositive supply yields unknown estimates, not zero;
deduplicate only verified duplicate fill IDs. Discontinuations, outside fills,
switching and inpatient supply are unknown unless captured.

## Create five tabs

| Tab | Useful content |
|---|---|
| Summary | Direct observed finding, source/window/as-of, resolved medication, governed versus derived definitions, candidate/fill/cycle counts, capture and truncation limits |
| Review List | Minimal patient ID, product, last observed fill and supply, estimated coverage end, closed/open gap days, evidence link/key and short factual reason for human review; no urgency score |
| Fill History | Stable fill/group IDs, dates, supply, product, accumulated coverage end, gap type/days and duplicate/missing-supply flags; sufficient evidence for listed candidates |
| Monthly Trend | Explicit period and denominator, counts and gap summaries; closed cycles assigned to next-fill month and open cycles to as-of month, labeled separately |
| By Drug Class | Actual class scope and counts, distinct patients identified as non-additive across classes; if insulin-only, label that scope rather than implying all medications |

If trend/class evidence is unsupported, keep the requested tab with a clear
unavailable explanation, not fabricated zero rows. No patient names, contacts
or policy numbers by default. Use approved minimal IDs only for the intended
review team; don't infer clinical need from a long gap.

## Reconcile and deliver

Reconcile Summary, Review List, Fill History, monthly and class views against
the same verified scope. Track patients, fills, closed cycles and open gaps
separately; explain excluded/unknown rows and rounding. Verify every narrative
claim (including encounter/ED context) has matching evidence; no unrelated
cross-fact implication. Do not extrapolate sampled totals.

Use a fresh filename such as `<resolved-medication>_Refill_Gap_Review_List.xlsx`
and expose actual dates/as-of in Summary. Confirm the real artifact/tool result
before reporting delivery. No public publication, sending, clinical advice,
insulin restart, automated triage or record changes. Reviewers decide next steps.
