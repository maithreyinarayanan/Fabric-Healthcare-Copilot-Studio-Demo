---
name: medication-coverage-review
description: Investigate chronic medication coverage and named-medication observed refill gaps, including insulin fill-history drill-downs. Use for pharmacy coverage questions and review candidates; not prescribing, clinical triage, payer denials, ontology journeys, or workbook formatting alone.
compatibility: Requires separately configured approved Fabric access to published HealthcareAnalyticsAgent and HealthcareDemoHLS with medication, prescription-fill and adherence-window fields. No tools or access are granted.
---

# Review observed medication coverage

Use approved `HealthcareAnalyticsAgent` / `HealthcareDemoHLS` evidence.
No SQL fallback, invented joins or assumed tool bindings. Missing access means
an explicit dependency gap and an offered structure-only draft without numbers.

## Question and source scope

1. Resolve chronic scope from actual `is_chronic`/`is_chronic_medication`
   fields; state the chosen definition. Confirm exact window, data currency/
   observed as-of, population and grouping. Don't assume latest fill equals
   complete source capture through that date.
2. For governed adherence use `Adherent Rate` and `Avg PDC Score` from
   `agg_medication_adherence`. Grain is patient/medication/measurement-period
   rows, not distinct patients. Inspect `measurement_period_start/end`,
   `covered_days`, `days_in_period`, `gap_days` and `total_fills`; there is no
   date-table relationship to this aggregate. A monthly filter on `dim_date`
   does not automatically filter adherence. Do not sum aggregate and fill
   facts together or label a derived gap as governed PDC.
3. For insulin or another named drug, resolve actual `dim_medication` name,
   generic name, RxNorm/class, strength, form and route. Show matching values
   and narrow ambiguity before treating multiple products as one regimen.
   The model links medication/patient/date to `fact_prescription`.

## Focused fill investigation

4. Request verified fill records with minimal stable patient ID, medication,
   `prescription_id`, `prescription_group_id`, `fill_date_key`, `fill_number`,
   `days_supply`, `quantity_dispensed` and relevant capture flags. Interpret
   YYYYMMDD fill keys as dates, not sums. Prescription groups/authorized refills
   don't prove complete orders, discontinuations or all sources.
5. Default to at most 10 review candidates. For each, obtain sufficient
   ordered history to compute the requested window, including a preceding
   fill and next fill where needed. State bounds/paging/truncation. A limited
   row sample cannot identify the globally longest gaps; need a supported
   complete-population ranking or label candidates as sample-only.
   Preserve the aggregate's exact medication/population/filters and distinguish
   boundary-history retrieval from the analysis window. Exclude future fills
   beyond observed as-of; define as-of as an exclusive observation cutoff.
6. State the convention: estimated coverage is **[fill date, fill date +
   valid days supply)**, exclusive end. For the same confirmed product use
   carry-forward stockpiling: next coverage starts at max(next fill date,
   prior coverage end). Closed gap = max(0, next fill date - prior coverage
   end); open gap = max(0, observed as-of - last estimated coverage end).
   Don't stockpile across different products without approved equivalence.
   Report last-fill supply separately from accumulated coverage end.
7. Deduplicate only verified duplicate fill IDs; do not collapse same-day
   distinct fills silently. Missing/nonpositive supply prevents gap estimation
   for that sequence: flag unknown, don't assume zero.    Disclose switching,
   discontinuations, outside pharmacies, inpatient supply, incomplete capture
   and unobserved consumption; these are unknown unless the source supports them.
8. For monthly/class trends, define cycle versus patient denominators and
   allocation: attribute closed gaps to next-fill month, open gaps to as-of
   month, with separate labels. Report the full observation interval even
   when only selected months are displayed. Don't force a trend from
   periodless aggregates or multiply counts through diagnosis facts.

## Useful handoff

Return the observed pattern, bounded candidates with factual review rationale,
fill evidence, exact method/window/as-of and data-quality questions. Reconcile
patient, fill and gap-cycle counts before narrative; state non-additive patient
counts across drugs. No inference of nonadherence, absent treatment, actual
consumption, causation or urgency from days alone. Never recommend insulin
restart/dose changes. Protect minimal IDs; no sending, publication or record
changes. Human pharmacy reviewers decide what, if anything, to do.
