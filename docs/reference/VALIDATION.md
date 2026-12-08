# Validation and customer-release status

**Status: deployment candidate; not yet verified end to end in Fabric.**
Repository checks are not a tenant deployment, licensing approval, clinical
validation or certification. Do not describe the demo as working end to end
until the required operator-run gates below pass.

## Evidence available

| Evidence | Scope and limitations |
|---|---|
| Read-only source audit | Public `main` baseline `911383cabca30e6e1f756b686581fefe8710ba2a`; structure, launcher, notebooks, guides and download/authentication paths inspected |
| Anonymous baseline access | Public API ZIP was a valid archive; 86 assets matched checkout hashes, including all 58 ontology exported parts. Original-owner ZIP/helper requests returned 404. These checks ran outside Fabric and predate the candidate changes |
| Offline regression checks | `python -m unittest discover -s tests -v`: source resolution, asset failures, complete inventory/target guard, operation states, credential separation, required graph/path behavior and launcher failure propagation. No live credentials or tenant resources |
| Product documentation | Current official references are linked in readiness/billing guides; tenant entitlements and current UI/API compatibility still need administrator confirmation |
| Live candidate evidence | **Not supplied.** No successful candidate workspace deployment, ontology traversal, model refresh, Studio scorecard, Cowork deck or cleanup is asserted |

Fixed seeds/reference dates are useful fixtures, not proof of byte-for-byte data
identity across unpinned library versions. Record the runtime and resolved
dependencies with every validation run.

## Operator-run acceptance

An authorized customer/operator follows only the published candidate guide in
their own tenant, in a new disposable approved workspace. Use an empty GitHub
token and no original-private-repository access. Do not accept author-only fixes
or unrecorded setup as a self-service pass.

| Required gate | Evidence needed | Current status |
|---|---|---|
| Readiness/cost review | Supported region/capacity/runtime, tenant features, scoped roles/licenses, allowed tools, correct Studio funding and spending owner | Not tested |
| Preflight/source | Exact published candidate commit, anonymous runtime downloads, complete inventory containing only launcher; target mismatch/denied inventory refuses mutation | Not tested in Fabric |
| Notebook/data deployment | Applied notebook definitions read back correctly; actual generator and triggered full-load pipeline/activities succeed | Not tested |
| Data contract | Required Gold tables populated; valid keys, current/SCD and fact grain; default 10,000 distinct patients with declared filters; capture other counts from results | Not tested |
| Model | Intended Gold binding, successful refresh, trusted measures, saved/read-back AI schema and instructions | Not tested |
| Ontology/graph | Compatible definition format/generation, target-only bindings, successful tracked load, all configured nodes and actual Patient/Encounter/Provider traversal | Not tested |
| Specialists | Published Analytics model-only and Relationship ontology-only; bounded, unsupported and denied-access tests under intended permissions | Not tested |
| Studio Preview | Correct tools/identity; Analytics, Relationship and sequential mixed calls preserve exact entity/period/status; partial failures disclosed | Not tested |
| Briefing | Human reconciles measures, units, grain, periods, filters, denominators and examples with evidence; no invented causes/actions | Not tested |
| Revenue Cycle Studio package | Approved import, mapped Fabric/Outlook connections, compatible file skills, authentication and sharing reviewed for all imported agents; only Revenue Cycle execution required | Not tested |
| Revenue Cycle HTML scorecard | Actual downloaded `revenue-cycle-scorecard.html` opens; payer, period, rates, denominators and amounts reconciled with governed Analytics results | Not tested |
| Revenue Cycle Cowork | Revenue Cycle Leader enabled; separately authorized Fabric IQ and PowerPoint tools work under approved identity and funding | Not tested |
| Payer-meeting deck | Actual PowerPoint opens with six slides; payer/period, trends, examples and review questions checked against evidence; discrepancies with Studio resolved | Not tested |
| Recovery/negative cases | Missing/HTML source, denied access, failed/timeout child operation, partial graph and existing-workspace cases cannot produce a success claim; only approved disposable test targets | Not tested live |
| Cleanup/retention | Owned resources reconciled; jobs/sharing stopped; retained storage, subscriptions and funding exposure reviewed; shared resources unaffected | Not tested |
| Independent completion | Another builder completes the required path without private access, hard-coded source IDs or author repair | Not tested |

Quality/Pharmacy reference runs, email, Microsoft 365/Teams, Power BI report
authoring, incremental work and RTI each need a separate record if selected.
Revenue Cycle Studio and Cowork are required gates above. Passing Analytics-only
or a single smoke query cannot substitute for a failed required ontology path.

## Private run record

Retain source commit, runtime/dependency versions, capacity SKU/region,
configuration, seed/reference date, stage/job/activity results, table checks,
trusted measures and agent/tool traces, observed consumption, reviewer decisions,
recovery and cleanup inventory in an approved private location.
Do not commit credentials, account/tenant/workspace IDs, billing details or
unredacted notebook output.

Publish only approved redacted captures and the **tested configuration and
scope**. Mark evidence as source-inspected, anonymous-download checked,
operator-reported, runtime-tested, blocked or not tested. One successful tenant
is not a universal compatibility guarantee.

## Release gates

The repository owner must approve redistribution/license terms for adapted
content, screenshots, packages and dependencies; no root license was present
at audit. Attribution in [sources](../README.md#sources-and-adaptations) is not
itself a license grant, and this change does not invent one.

Technical and data reviewers must approve the acceptance record and synthetic/
non-clinical boundaries. Check links/anchors, remove private identifiers, and
tie success captures and any support statement to the published revision.
Until these gates pass, retain the candidate warning.
