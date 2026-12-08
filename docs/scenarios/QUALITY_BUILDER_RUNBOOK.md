# Quality briefing: reference scenario

**Reference, not the required Revenue Cycle journey.** See the
[Revenue Cycle builder runbook](REVENUE_CYCLE_BUILDER_RUNBOOK.md) for the
required Healthcare agent scenario and Cowork deck. Use this example after Modules 0-6 pass
in your tenant. Synthetic data only. Rehearse
with actual results and an operator-verified patient ID; do not reset a working
backend to match a historic story. No email, channel or packaged report is needed.

## 1. Frame the question and architecture

Show the [current architecture](../../README.md#architecture) and explain:
“The model calculates governed metrics; the ontology follows actual relationships;
Studio brings the evidence together. People review interpretation and decisions.”

Name the exact source revision and tested scope in your private rehearsal record.
Reference/sample screenshots are illustrations, not this run's evidence.

## 2. Measure the observed pattern

Ask in Studio Preview:

```text
Show recorded readmission rate by encounter type, with flagged and total
encounters. State the actual available time period, date basis and filters.
```

Inspect the Analytics tool call and compare with trusted model results.
Explain that `[Readmission Rate]` uses its defined encounter denominator; it is
not a validated eligible-index 30-day rate. Predicted risk is not an outcome.
If you cannot reconcile a figure, stop and label the gap.

## 3. Inspect a connected example

Use a known synthetic ID you checked in Module 4:

```text
For synthetic patient <known patient ID>, show up to 5 encounters and treating
providers. Explain the actual relationship path. Do not return contact details.
```

Check the Relationship tool, ID, path, source records and tighter five-record
bound. The example is illustrative, not the denominator or evidence of cause.
Do not imply it belongs to a cohort/filter that was not actually verified.
Module 6's separate mixed-route test establishes aggregate-to-example handoff;
an independent patient query alone does not.

## 4. Prepare the briefing

Use Module 6's briefing prompt. Ask for the question, governed evidence, period,
population/denominator, illustrative examples, limitations and review questions.
Findings, hypotheses and missing evidence must remain distinct.

The reviewer checks every number, unit, period, filter and source against actual
model/query/tool evidence. Decline treatment advice, invented hospital mappings,
causal claims and implied prevented readmissions. Do not present an unsupported
relationship, unavailable measure or failed tool as complete.

## 5. Close honestly

State what ran, what was verified, what remains uncertain and what a person
should review next. The result is a **reviewed meeting brief**, not an automated
clinical recommendation or production readiness claim.

If the live tool fails, show a labeled previous sample only as an illustration
and disclose the failure. Do not describe a prerecorded/sample output as live.
Then follow [cleanup or deliberate retention](../../lab-guide/08-reconcile-and-cleanup.md).
