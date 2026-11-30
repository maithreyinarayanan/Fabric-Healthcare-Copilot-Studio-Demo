---
name: quality-meeting-briefing
description: Prepare an editable quality meeting deck from verified readmission investigation, including what changed, concentrations, bounded evidence, and questions. Use for a quality briefing artifact; not a generic report/email, treatment plan, pharmacy review list, or payer meeting.
compatibility: Requires approved published HealthcareAnalyticsAgent and HealthcareDemoHLS evidence plus native host PowerPoint capabilities. No document engine, tools, or source access are bundled.
---

# Prepare the quality meeting

Make a fresh editable deck from verified analysis, not a fixed template or
sample findings. Use the host's native PowerPoint capability; layout may vary.
Never invent a tool binding, configured Cowork-to-Studio route or patient output.

## Establish the evidence

Confirm the meeting audience, requested five slides (or explicit count), source,
exact analysis window/as-of, filters and definitions. If analysis is absent,
obtain it through separately configured approved `HealthcareAnalyticsAgent` /
`HealthcareDemoHLS`. If data access is missing, explain the dependency and offer
**structure-only draft, no verified data**. If document tools are missing,
provide verified slide content in chat and state no PowerPoint file was made.

Use governed `Readmission Rate` and `Total Encounters`; the repository rate
is flagged encounters / all encounters in context, not a verified
eligible-index 30-day measure. Preserve any inpatient+emergency denominator
separately. Verify partial periods, eligible windows/planned flags if known,
small cells and missing index-stay links. Risk scores are not observed outcomes;
the demo `Quality Score` is not accreditation performance.

Hospital names have no defined facility mapping in this model. Diagnosis
fields are allowed after the Analytics expansion, but no direct
diagnosis-to-encounter relationship or automatic reverse patient filtering
supports diagnosis-specific readmission rates. Use only owner-verified support;
no SQL fallback, invented joins, benchmark targets or causal conclusions.

## Build five slides

1. **What changed:** direct finding, precise window, monthly rate/count trend
   and denominator. Don't assume an increase.
2. **Where it is happening:** supported group breakdown and contribution,
   comparable volumes and rates; state hospital mapping gaps.
3. **Cases to review:** a few approved minimized encounter examples with the
   exact aggregate population/window/filters and stated ordering. Default
   at most 10; sample rows do not validate population totals.
4. **What remains uncertain:** observation/eligibility limits, missing
   mappings, small cells and competing hypotheses, separated from findings.
5. **Meeting questions:** evidence needed, human review owners/next steps
   when supplied; no invented commitments or treatment recommendations.

Put source, date basis/as-of, denominator and material limitations on relevant
slides or notes. Keep patient identifiers out of general-audience slides;
include approved minimal review IDs only if needed for the intended reviewers.
Never include contacts or policy numbers.

## Check and deliver

Compare slide values, chart periods, group totals and narrative against the
verified source; check percentage versus percentage-point changes. Do not
infer significance or link an example to an index stay without evidence.
Use the actual period in the filename, such as
`Readmissions_Quality_Review_<period>.pptx`; no month or finding is fixed.

Report the real editable artifact location and any unresolved gaps. Do not
claim a file exists without tool confirmation, send/publish it, or change
records. Human reviewers retain treatment and operational decisions.
