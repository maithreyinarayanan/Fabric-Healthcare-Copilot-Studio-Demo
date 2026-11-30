# Pharmacy Leader

![Pharmacy Leader: capsule and coverage marks](color.png)

Start with chronic medication coverage, focus on an observed product, then
prepare a review list. This portable source plugin has
[medication-coverage-review](skills/medication-coverage-review/SKILL.md) and
[pharmacy-review-list](skills/pharmacy-review-list/SKILL.md).

## Paste these in order

> When are we seeing the biggest gaps in chronic medication coverage?

> Let's focus on insulin. Which patients have the longest gaps between fills, and what does their refill look like?

> Put together a review list for the pharmacy team, with a short summary of why each patient needs a closer look.

Resolve insulin to the actual product/class values, including strength/form/
route. Don't assume different products are interchangeable. Estimated gaps
are possession evidence, **not** observed consumption, nonadherence, absence
of treatment or an instruction to restart insulin.

Artifact naming example from the historical workflow:
`Insulin_Refill_Gap_Review_List.xlsx`, with **Summary**, **Review List**,
**Fill History**, **Monthly Trend**, **By Drug Class** tabs. Use the resolved
medication and actual observation period/as-of in a fresh file; no fixed
patient identities, months or results are bundled.

## Dependencies and review

Separately configured, approved Fabric access to published
`HealthcareAnalyticsAgent` / `HealthcareDemoHLS` with named medications,
prescription fills and adherence measurement-window fields, plus native host
Excel tools, are required. This plugin grants neither tools nor access and
configures no Cowork-to-Studio route. No report engine or patient report is
bundled. Missing data means a clearly labeled structure-only draft; missing
Office tools means verified content in chat, not a claimed workbook.

Keep governed PDC/Adherent Rate separate from derived observed fill gaps.
State complete-history/truncation limits, supply/overlap rules, exact windows
and reconciliation. No SQL fallback, invented joins, clinical urgency from
days alone or autonomous treatment/record changes. Use minimal approved IDs;
review lists are sensitive even for synthetic data. No sending/publication.

This directory is editable **source**. Upload
[Pharmacy_Leader_Cowork.zip](../../packages/Pharmacy_Leader_Cowork.zip), the native
M365 app package containing its reviewed `manifest.json`, two skills and PNGs.
The [upload guide](../../README.md) records user-supplied publisher/URL metadata
and the outstanding tenant/policy acceptance caveat. Original `color.svg` /
`outline.svg` accompany the 192x192 color and 32x32 white/transparent PNGs.
Official-schema/local archive checks passed. The user's screenshots show
Pharmacy Leader in Added, its two skills and enabled toggle, with Fabric IQ
already added. Data access, runtime queries and artifact generation remain
unverified.
