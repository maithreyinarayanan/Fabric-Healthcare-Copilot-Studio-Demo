---
name: payer-meeting-briefing
description: Prepare an editable payer meeting deck from verified claims and denial investigation, covering trends, reasons, bounded claim examples and discussion questions. Use for a revenue-cycle meeting artifact; not generic email/reporting, pharmacy review lists, clinical advice, or appeal submission.
compatibility: Requires approved published HealthcareAnalyticsAgent and HealthcareDemoHLS claims evidence plus native host PowerPoint capabilities. No document engine, tools, or source access are bundled.
---

# Prepare the payer meeting

Create a fresh editable deck with native host PowerPoint tools. Layout may vary;
don't use sample findings or claim an unconfigured Cowork-to-Studio route.

## Establish the evidence

Confirm resolved payer, meeting audience, six slides (or explicit count),
calendar/fiscal quarter, exact dates/as-of, claim/payment date basis, filters,
source and measure definitions. Obtain missing analysis only through separately
configured approved `HealthcareAnalyticsAgent` / `HealthcareDemoHLS`.
Packaging does not grant tools/access. Missing source means an explained gap
and offered **structure-only draft, no verified data**; missing Office tools
means grounded slide content in chat, not a claimed PowerPoint file.

Use governed `Total Claims`, `Denial Rate`, `Total Billed`, `Total Paid` and
`Collection Rate`. Denial Rate uses denied/ALL claims in context; a decided-only
view needs actual verified statuses, a separate denominator and label. Keep
pending/backlog visible. Billed versus paid versus denied billed dollars are
different; none establishes realized loss. `At Risk Revenue` is predicted High/
Medium denial-risk billed dollars, not denied loss.

Claim-date filters are active; payment dates are inactive and require verified
treatment. Resolve payer values from the source, inspect unexpected claim-type/
status composition and incomplete months. No SQL fallback, invented joins,
fixed quarter, assumed Part A coverage, benchmark or causal attribution.

## Build six slides

1. **Meeting focus:** direct evidence-based finding and resolved payer/quarter.
2. **Monthly claims and denials:** volumes, rates, denominators, percentage-point
   changes and incomplete-period labels, not averaged monthly rates.
3. **Denial reasons:** ranks by denied-claim count and denied billed dollars,
   blank/unknown reasons and remainder retained for reconciliation.
4. **Financial and backlog context:** billed, paid, collection and pending
   composition; distinguish claim-date from payment-date views.
5. **Claim examples:** a few approved minimized rows from the same exact
   payer/window/status/reason scope, with ordering and bound (default maximum
   10). No invented encounter enrichment or public patient identifiers.
6. **Questions for the payer:** clarify mappings, reason documentation, capture
   and hypotheses; proposed human next steps, not assumed commitments.

Carry source, exact periods/as-of, measure meanings and material limitations
into slide labels/notes. The model has no direct claim-to-encounter relationship;
keys alone aren't a path. A connected journey needs separately configured
ontology support. Keep examples distinct from population evidence.

## Check and deliver

Reconcile monthly totals, denied reason counts/billed dollars, financial views
and narrative with the same verified filters. Don't extrapolate samples, infer
statistical significance, guaranteed loss or recovery. Review claim examples
for minimal identifiers; general-audience decks should omit them unless needed
and approved for the review team.

Name the new artifact from actual payer/period, such as
`<payer> <quarter-year> Claims and Denials Review.pptx`. Report the confirmed
editable artifact location and outstanding gaps. No automatic email/publication,
appeal submission, patient/claim record changes or clinical advice.
Human reviewers retain treatment and operational decisions.
