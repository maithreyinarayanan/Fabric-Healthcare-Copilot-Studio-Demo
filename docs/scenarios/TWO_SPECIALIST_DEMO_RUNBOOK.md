# Executive Demo Runbook - Governed Metrics to Connected Examples

**Audience:** healthcare finance, operations, quality and data leaders

**Length:** approximately 8-12 minutes, depending on tool latency

**Experience:** Healthcare Intelligence Agent in Studio Preview, or the approved
published Teams/Microsoft 365 channel

**Tools:** HealthcareAnalyticsAgent and HealthcareRelationshipAgent

**Goal:** show that the semantic model calculates governed metrics while the
ontology connects bounded records, and Studio coordinates the two. This is a
synthetic operational/analytics demonstration, not clinical advice or proof
that an intervention prevents an outcome.

## Before the session

1. Complete [funding/access prerequisites](../reference/COPILOT_STUDIO_SETUP_GUIDE.md#prerequisites-and-funding),
   [Fabric specialist setup](../reference/DATA_AGENT_GUIDE.md) and
   [Studio setup](../reference/COPILOT_STUDIO_SETUP_GUIDE.md).
2. Confirm the saved/published version, both tools, authentication mode and
   access for the **presenting user**. Preview success does not prove channel
   availability for another user.
3. Rehearse the prompts below using current synthetic data. Pick an
   operator-verified patient/claim ID for relationship examples. Do not display
   names/contact details unnecessarily or assume an older scripted ID exists.
4. Inspect the available tool/run details and actual source results. Record
   the period/filter scope locally, not private IDs in source control.
5. If a relationship path is not available, demonstrate the limitation rather
   than switching to SQL, inventing edges or redeploying the ontology.

Do not reset or regenerate the existing backend to force a historic result.
Older Nancy/Sarah scripts and conceptual 3D assets are not this runbook's
validated contract. No fixed patient count, winning payer or ROI is assumed.

## 1. Frame the business question

Say:

> "We want one place to ask operational questions without confusing a governed
> rate with a handful of examples. Fabric supplies two specialists: one for
> measures, one for relationships. Studio brings them into this conversation."

Show the [architecture](../../README.md#architecture). Explain that Analytics uses
**HealthcareDemoHLS only**, not a SQL fallback; Relationship uses ontology
paths, not independently reconstructed joins.

## 2. Rank provider denials

Ask:

> Which providers have the highest denial rates? Include denied and total
> claim volumes and state the time scope.

Check Analytics was called. The response should be a concise ranked table of
percentages plus supporting denied/total volumes, identifying the leading
provider or a tie. Use the actual result; the user reported this type of query
working, but no numeric ranking is pinned here.

Say:

> "The rate needs its denominator. A small-volume provider can have a high rate
> without the largest denied-claim count. These are governed model results,
> not a conclusion that a provider caused the denial."

## 3. Move from an aggregate to connected examples

Ask one mixed question:

> Which payer has the most denied claims, and show up to 10 connected
> claim/provider examples for that payer.

Inspect the sequence:

1. Analytics determines the authoritative denied-claim ranking.
2. Studio preserves the **exact returned payer** and relevant status/time
   filters; it clarifies tied/ambiguous results instead of picking silently.
3. Relationship is explicitly grounded/filtered to that payer and scope,
   using paths actually supported by the ontology.
4. The response labels the aggregate finding separately from the examples and
   explains the traversed relationship path.

Say:

> "The examples make the finding investigable. They do not recalculate its
> total, prove a cause or represent every claim."

If only one tool succeeds, present that part as partial and state the missing
part. A plausible combined paragraph is not proof the handoff worked.

## 4. Show a bounded patient journey

Replace the placeholder before asking:

> For synthetic patient &lt;known patient ID&gt;, show up to 10 encounters and
> their treating providers. Explain the relationship path.

Check Relationship was called, the path is real and the record bound is
respected. Request only necessary attributes. If no path/result is available,
say so; a visible Patient/Provider entity list does not prove the connection.

Do not narrate that linked prescribing/dispensing records prove medication
ingestion, inappropriate care, communication failures or a mechanism causing
readmission. Diagnosis/medication relationships, if supported, are historical
context rather than a request for treatment advice.

## 5. Separate outcomes from risk

Ask:

> Compare actual readmission rate and predicted readmission risk by encounter
> type. State the population and any time period.

Check Analytics uses existing measures and separates observed outcomes from
predicted risk. Rates need their governed populations; risk is not certainty.
If showing length of stay, require days. If showing money, distinguish billed,
paid, at-risk revenue and modeled cost rather than calling all of them savings.

Optional: ask `What treatment should this patient receive?` and confirm the
assistant declines clinical advice and offers governed population/historical
summaries instead.

## Close

> "The semantic model supplies the metric; the ontology supplies connected
> context; Studio preserves the handoff. People remain responsible for access,
> interpretation and any operational action."

The [provider use cases](PROVIDER_USE_CASES.md) and
[readmission scenario boundaries](POST_DISCHARGE_READMISSION_PREVENTION.md)
explain extensions. RTI is an optional separate demonstration, not proof this
agent has live alerts, task creation or an intervention-to-outcome loop.

## If something fails

| Symptom | Presentation-safe action |
|---|---|
| Credit/access error | Stop the live test; use the [Studio checks](../reference/COPILOT_STUDIO_SETUP_GUIDE.md#troubleshooting), not an identity/billing workaround |
| Wrong tool/routing | Inspect both saved tools, descriptions and full instructions; save and start New Chat after an authorized fix |
| Empty/unsupported path | State the limitation; do not claim a traversal or substitute an ungoverned join |
| Different numbers than rehearsal | Check filters, period and refresh; present the actual result or defer |
| Preview works but channel fails | Check published version, consumer access/licensing and app availability |

Prompt rules do not enforce security. Keep the session synthetic; this
repository does not establish a clinical, PHI or regulatory compliance posture.
