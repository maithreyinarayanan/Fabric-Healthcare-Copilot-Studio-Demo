---
name: claims-denials-investigation
description: Investigate payer claims and denial changes by month, denial reason, claim volume and billed dollars, with bounded examples. Use for revenue-cycle analysis before a payer meeting; not medication coverage, clinical advice, ontology journeys, or appeal submission.
compatibility: Requires separately configured approved Fabric access to published HealthcareAnalyticsAgent and HealthcareDemoHLS claim, payer and date fields with governed measures. No tools or access are granted.
---

# Investigate payer claims and denials

Use approved `HealthcareAnalyticsAgent` / `HealthcareDemoHLS`; no SQL fallback,
invented joins or assumed tools. If unavailable, explain the missing source and
offer a labeled structure-only draft without numbers.

## Question

1. Resolve "Medicare Part A" or another payer to actual `dim_payer` values,
   not insurance-provider text or an assumed mapping. Confirm ties/ambiguous
   payer names. Resolve "last quarter" to an explicit calendar/fiscal interval
   against source coverage; state start/end, claim-date basis, observation
   as-of, incomplete months and whether the requested quarter is available.
2. Request governed `Total Claims`, `Denial Rate`, `Total Billed`,
   `Total Paid`, `Collection Rate` and supporting denied counts with the
   same payer/window. Use an existing supported denied-count measure or
   `Total Claims` filtered by `denial_flag = 1`, not a fabricated measure name.
3. `Denial Rate` is denied / **ALL** claim rows in context. A denied/DECIDED
   rate needs verified status membership and a separate label/denominator;
   don't assume statuses solely from examples/comments. Show pending/backlog
   volume separately. `Collection Rate` is paid / billed. `At Risk Revenue`
   uses High or Medium predicted denial risk; it is neither denied dollars
   nor realized loss.

## Focused investigation

4. Compare monthly counts, percentages, percentage-point changes, billed and
   paid amounts. Avoid averaging monthly rates; preserve denominator and
   partial-period labels. Claim dates have an active date relationship;
   payment dates are inactive and need verified date treatment such as the
   existing `Paid by Payment Date` measure.
5. Within denied claims, rank `primary_denial_reason` by denied-claim count
   and denied **billed** dollars separately. Use supported measures/filters;
   retain blank/unknown reasons, ties and the remainder so totals reconcile.
   Claim reason is not a verified causal root cause or an appeal outcome.
6. Inspect `claim_type` and `claim_status` composition under the resolved
   payer. Pharmacy/professional types under Part A, unexpected status/flag
   combinations or unmatched labels are data-quality questions, not proof
   of policy violations. Don't hardcode payer coverage semantics.
7. For requested examples return at most 10 rows by default (or explicit
   bound), stable ordering (for example billed descending then claim ID),
   minimal `claim_id`, date, type, status, flag, reason, billed/paid amounts
   and payer. Preserve **exact** aggregate payer/window/status/reason scope;
   disclose unsupported filters and truncation. Samples never establish totals.
8. These are bounded Analytics rows, not ontology traversal. Connected
   claim/provider/encounter journeys need separately configured ontology
   access; no direct claim-to-encounter model relationship is defined despite
   `encounter_key`. Do not invent a join to enrich examples.

## Useful handoff

Return the finding, monthly/reason tables, minimized examples if requested,
source/window/as-of, measure definitions and focused meeting questions.
Separate findings, hypotheses and mapping/capture issues. Denied billed dollars
are not write-offs, recoverable revenue or guaranteed loss; predicted risk is
not certainty. No invented benchmarks, significance or causal conclusions.
Protect review IDs; no publication, emailing, appeals, record changes or
clinical advice. Human reviewers retain operational decisions.
