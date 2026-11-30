# Quality Leader

![Quality Leader: shield and outcomes pulse](color.png)

Start with the readmission question, find the concentration, then prepare the
quality meeting. This portable source plugin has
[readmissions-investigation](skills/readmissions-investigation/SKILL.md) and
[quality-meeting-briefing](skills/quality-meeting-briefing/SKILL.md).

## Paste these in order

> How have our readmissions been trending over the last six months? Is the increase concentrated anywhere?

> Break that down by hospital and admission type. Pull a few cases from the group driving the increase so we can review them.

> Make five slides for the quality meeting: what changed, where it's happening, and what we need to investigate.

Only describe an increase if the evidence shows one. The model has admission
type and facility keys but **no hospital-name dimension/mapping**. State that
gap and use a verified alternative grouping with clear labels, not fictional
hospital names. Diagnosis-coded counts are supported after expanded selections;
diagnosis-specific readmission rates need verified cohort propagation.

Artifact naming example from the historical workflow:
`Readmissions_Quality_Review_Oct2026.pptx`. Use the **actual analysis period**
in a new filename; October 2026 is not a fixed filter or result.

## Dependencies and review

Separately configured, approved Fabric access to published
`HealthcareAnalyticsAgent` / `HealthcareDemoHLS`, including the expanded
diagnosis/medication/fill scope, and native host PowerPoint tools are required.
This plugin grants neither tools nor access and configures no Cowork-to-Studio
route. It contains no document engine or patient report. If data is missing,
offer only a labeled structure-only draft; if Office tools are missing, return
verified content in chat, not a claim that a file exists.

Keep governed measures authoritative, exact periods/filters and denominators
visible, outcomes separate from predicted risk, and bounded examples separate
from the population. No SQL fallback or invented joins. Use minimal IDs only
for approved review; no public patient output, sending or clinical decisions.

This directory is editable **source**. Upload
[Quality_Leader_Cowork.zip](../../packages/Quality_Leader_Cowork.zip), the native
M365 app package containing its reviewed `manifest.json`, two skills and PNGs.
The [upload guide](../../README.md) records the user-supplied publisher/URL
metadata and the outstanding tenant/policy acceptance caveat.
Original `color.svg` / `outline.svg` accompany the 192x192 color and 32x32
white/transparent PNGs. Official-schema/local archive checks passed, and the
user's screenshot shows Quality Leader in Added alongside existing Fabric IQ.
Data access, runtime queries and artifact generation remain unverified.
