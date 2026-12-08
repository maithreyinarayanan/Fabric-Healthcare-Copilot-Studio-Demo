# Revenue Cycle: governed evidence to a payer meeting

**Required builder journey: Fabric + Copilot Studio + Cowork.** Use synthetic
data in an approved tenant. Complete Modules 0-6 and 8 and rehearse with actual
results. Quality and Pharmacy remain reference personas. Email and channel
publication are optional.

## 1. Frame the payer question

Show the [interactive journey](https://maithreyinarayanan.github.io/Fabric-Healthcare-Copilot-Studio-Demo/)
or [static architecture](../../README.md#architecture). Explain:

> The model supplies governed measures, the ontology supplies supported
> connected examples, and Studio coordinates the two. The Revenue Cycle
> Studio agent builds a scorecard. Cowork independently queries the analytical
> foundation and builds a payer-meeting deck. People review both artifacts.

Confirm approved funding, identity and tool access for all three services.
Use the actual available period, not an assumed current quarter or sample payer.
Record the source revision and scoped test evidence privately.

## 2. Find the denial concentration in Studio

In the two-specialist **Healthcare Intelligence Agent**, ask:

```text
Which payer has the most denied claims? Include denied and total claim counts,
the governed denial rate, billed and paid amounts where supported, and the
actual period and status filters. Explain each measure's population.
```

Inspect the Analytics call and reconcile results with the semantic model.
If there is a tie or unsupported measure, resolve or disclose it. Highest
denied count is not necessarily highest denial rate; denied billed dollars
are not realized losses, guaranteed recoveries or savings.

## 3. Investigate supported connected examples

```text
For that exact payer and period, show up to 10 connected denied-claim/provider
examples using supported ontology paths. Preserve the status filters, explain
the relationship path, and keep aggregate findings separate from examples.
```

Verify the Relationship tool, exact payer, time/status scope and ten-record
bound. If the ontology cannot apply a filter or traverse the path, state the
limitation. Do not substitute invented joins or portray unfiltered examples
as belonging to the aggregate. Also complete Module 6's independent routing
checks; one mixed prompt is not a substitute for all three routes.

## 4. Produce the required Studio scorecard

Follow [Module 6's required package setup](../../lab-guide/06-connect-copilot-studio.md#6-required-revenue-cycle-briefing-agent-and-html-scorecard).
Open the separate **Revenue Cycle Briefing Agent**, which uses Analytics only.
It does not inherit the orchestrator's conversation or Relationship tool.

Ask for a payer briefing using the verified payer and period, then:

```text
Create the Revenue Cycle HTML scorecard for this verified payer and period.
Use only returned Fabric evidence. Include supported claim volumes, denial
rates and financial context, with definitions, filters, missing evidence and
questions for human review. Generate revenue-cycle-scorecard.html.
```

Download and open the actual HTML. Reconcile every figure with source/tool
evidence. The report skill's sample data and historical screenshots are not
acceptance evidence. If generation fails, this stage is incomplete.
Do not email the artifact unless separately approved, reviewed and confirmed.

## 5. Produce the required Cowork payer-meeting deck

Follow [Module 8](../../lab-guide/08-cowork-and-outcomes.md). Enable
**Revenue Cycle Leader** and independently authorize Fabric IQ and PowerPoint.
Studio publication does not configure these tools or pass conversation state.

Use the [original three-prompt workflow](../../cowork/plugins/revenue-cycle-leader/README.md#try-it),
replacing its sample payer and quarter with the verified payer and period:

```text
We're preparing a meeting with <verified payer> about <verified period>.
How did their claims and denials look? State the measures, period and filters.

What changed month to month? Which denial reasons account for the most claims
and billed dollars, where the model supports that analysis?

Build a six-slide PowerPoint for that payer meeting, with the supported trends,
financial context, a few clearly labeled claim examples, limitations and the
questions we should bring. Use the actual payer and period in the filename.
```

Replace placeholders before asking. Check Cowork's own returned source
evidence. Compare its payer, population, dates, rate definitions and amounts
with Studio; explain differences rather than forcing identical numbers.
Open the generated PowerPoint and confirm **six slides**. A text outline,
failed tool call or historical sample is not a completed deck.

## 6. Review and close

Required evidence is **tested two-specialist Studio routing, a reviewed Revenue
Cycle HTML scorecard, and a reviewed six-slide Cowork payer-meeting deck**.
Keep findings, hypotheses and missing evidence distinct. Do not claim a denial
cause, recovered revenue, clinical benefit or production readiness.

If a stage fails, state exactly what passed and what remains blocked; do not
describe the whole journey as complete. Finish with
[cleanup or deliberate retention](../../lab-guide/09-cleanup.md), including
imported agents, Cowork tools/artifacts and remaining billing exposure.
