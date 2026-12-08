# Revenue Cycle: governed evidence to a payer meeting

**Required builder journey: Fabric + Copilot Studio + Cowork.** Use synthetic
data in an approved tenant. Complete Modules 0-8 and rehearse with actual
results. Quality and Pharmacy remain reference personas. Email and channel
publication are optional.

## 1. Frame the payer question

Show the [interactive journey](https://maithreyinarayanan.github.io/Fabric-Healthcare-Copilot-Studio-Demo/)
or [static architecture](../../README.md#architecture). Explain:

> The model supplies governed measures, the ontology supplies supported
> connected examples, and Healthcare Intelligence Agent coordinates the two
> data agents in Studio. Revenue Cycle is the scenario we follow with questions
> and prompts, not another Studio agent. Cowork independently queries the
> analytical foundation and builds a payer-meeting deck. People review the evidence.

Confirm approved funding, identity and tool access for all three services.
Use the actual available period, not an assumed current quarter or sample payer.
Record the source revision and scoped test evidence privately.

## 2. Find the denial concentration in Studio

In **Healthcare Intelligence Agent**, connected to both Fabric data agents, ask:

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

## 4. Prepare the briefing in the same Healthcare agent

Continue the verified conversation in **Healthcare Intelligence Agent**, using
[Module 6's briefing step](../../lab-guide/06-connect-copilot-studio.md#5-produce-and-review-the-briefing):

```text
Prepare a concise payer-meeting briefing from the results we just verified.
Include the question, source, time period, population, governed measure,
numerator/denominator where available, and at most 10 connected examples.
Separate findings, hypotheses and missing evidence. Examples are not the
aggregate denominator. Finish with questions for human review.
```

Reconcile the in-chat briefing with actual source/tool evidence. Do not assume
the Healthcare agent can generate HTML or send email: those are separate
capabilities, not prerequisites for this scenario.

Rafael's [original packaged examples](../../solutions/FabricMCSDemos/README.md)
retain additional prompts, screenshots and scorecard-generation examples.
They are references, **not a second required Studio agent or solution import**.
Sample files and historical screenshots are not evidence of this run.

## 5. Produce the required Cowork payer-meeting deck

Follow [Module 7](../../lab-guide/07-cowork-and-outcomes.md). Enable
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

Required evidence is **tested Healthcare agent routing through both Fabric
data agents, a reviewed Revenue Cycle briefing, and a reviewed six-slide
Cowork payer-meeting deck**.
Keep findings, hypotheses and missing evidence distinct. Do not claim a denial
cause, recovered revenue, clinical benefit or production readiness.

If a stage fails, state exactly what passed and what remains blocked; do not
describe the whole journey as complete. Finish with
[cleanup or deliberate retention](../../lab-guide/08-reconcile-and-cleanup.md), including
the Healthcare agent, Cowork tools/artifacts, any separately imported examples
and remaining billing exposure.
