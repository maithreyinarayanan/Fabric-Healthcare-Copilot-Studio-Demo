# Revenue Cycle Leader

![Revenue Cycle Leader: claim and payment coin](color.png)

Start with a payer question, investigate changes and denial reasons, then
prepare the meeting. This portable source plugin has
[claims-denials-investigation](skills/claims-denials-investigation/SKILL.md)
and [payer-meeting-briefing](skills/payer-meeting-briefing/SKILL.md).

## Paste these in order

> We're meeting with Medicare Part A next week. How have their claims and denials looked over the last quarter?

> What's changed month to month? Which denial reasons account for the most claims and billed dollars?

> Build a six-slide deck for the meeting, with the key trends, a few claim examples, and the questions we should bring to them.

Resolve the payer from actual model values. Check unexpected claim types
under that payer rather than assuming the name establishes coverage rules.
Denied billed dollars are not realized loss. Pending claims can change an
all-claims denial-rate denominator.

Artifact naming example from the historical workflow:
`Medicare Part A Q3 2026 Claims and Denials Review.pptx`. Use the **resolved
payer and actual quarter** in a new filename, never a fixed October-era result.

## Dependencies and review

Separately configured, approved Fabric access to published
`HealthcareAnalyticsAgent` / `HealthcareDemoHLS`, selected payer/claim/date
fields and governed financial measures, plus native host PowerPoint tools,
are required. Expanded diagnosis/medication/fill fields are part of the shared
Analytics target, not a reason to invent cross-fact joins. This plugin grants
neither tools nor access and configures no Cowork-to-Studio route.

No document engine or patient report is bundled. Missing source data means
a labeled structure-only draft; missing Office tools means verified content
in chat, not a claimed file. Preserve payer/period/status scope, compare
denied/ALL versus explicitly defined decided populations, and reconcile
reason totals. Bounded claim IDs are for approved review only, not public
output. No SQL fallback, fabricated loss, autonomous appeal submission,
clinical decisions or sending.

This directory is editable **source**. Upload
[Revenue_Cycle_Leader_Cowork.zip](../../packages/Revenue_Cycle_Leader_Cowork.zip),
the native M365 app package containing its reviewed `manifest.json`, two skills
and PNGs. The [upload guide](../../README.md) records user-supplied publisher/URL
metadata and the outstanding tenant/policy acceptance caveat. Original `color.svg` /
`outline.svg` accompany the 192x192 color and 32x32 white/transparent PNGs.
Official-schema/local archive checks passed, and the user's screenshot shows
Revenue Cycle Leader in Added alongside existing Fabric IQ. Data access,
runtime queries and artifact generation remain unverified.
