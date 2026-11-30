# Readmission Investigation - Evidence and Extension Boundaries

The current demonstration supports **governed population summaries and bounded
connected-record investigation** over synthetic data. The historical filename
does not mean the repository prevents readmissions or implements a clinical
care-management workflow.

Use [the executive runbook](EXECUTIVE_DEMO_RUNBOOK.md) for the current Studio
presentation and [sample questions](SAMPLE_QUESTIONS.md) for expected behavior.
No diagnoses, treatment recommendations, prescribing or clinical actions are
provided by this agent.

## Why connect the information?

Encounter outcomes, predicted risk, medication possession, payer/claim
information and community context often live in separate systems. A useful
analytics demonstration first measures the population, then shows the
relationships that are actually available for a particular synthetic record.
That reduces context switching without claiming a relationship explains a
clinical outcome.

## Current demonstration flow

1. Ask Healthcare Intelligence Agent for an available readmission measure or
   risk comparison. Studio routes to **HealthcareAnalyticsAgent**, using
   **HealthcareDemoHLS only**.
2. Inspect the governed measure, period, population, units and supporting
   volume. Do not confuse an actual readmission flag/rate with a risk score.
3. For a known synthetic patient, ask **HealthcareRelationshipAgent** for
   bounded encounters/providers or other supported relationships. It uses
   **Healthcare_Demo_Ontology_HLS** paths, not independent joins.
4. For a supported mixed request, Analytics runs first and Studio preserves the
   exact returned entity/value and scope for Relationship. Connected examples
   remain distinct from the aggregate finding.
5. State missing measures/paths explicitly. Do not construct a patient worklist
   from an aggregate result or assume a patient belongs to a cohort without
   supporting returned evidence.

No background patient monitoring, clinical policy retrieval, outreach,
scheduling or task creation is implied by these steps.

## Capability boundaries

| Capability | Repository/current design | Demonstration boundary |
|---|---|---|
| Actual readmission and predicted-risk measures | Curated encounter data and semantic model | Use existing available measures; describe populations and risk separately |
| Length of stay | Semantic-model encounter measures | Days, relevant scope; not proof of avoidability |
| Adherence/PDC by drug class or therapeutic area | Selected adherence aggregate | Possession/coverage measure; adherence rows are not distinct patients |
| Bounded patient/encounter/provider investigation | Relationship agent's intended ontology source | Actual edge/binding/traversal support must be checked |
| Diagnosis, prescription and medication relationships | Visible ontology entities | Connected examples only where supported, not proof Analytics can aggregate those details |
| Recorded diagnosis-coded populations and named-medication/fill analysis | Approved four-table Analytics expansion; apply and test in Fabric | Existing measures and supported bounded model rows; no assumed diagnosis-to-encounter filtering |
| ADT, care-gap and high-cost scoring | Optional RTI notebooks/dashboard | Separate extension and access/configuration; not automatically available in Studio |
| Discharge-prescription non-fill within a time threshold | Not implemented by this Studio flow | Requires orders, matching dispense events and elapsed-time logic |
| Clinical guideline/policy recommendations | Not part of the two-tool configuration | Reference documents are not connected Studio knowledge or clinical authority |
| Follow-up/outreach tracking and care-manager tasks | Not implemented | Requires explicit workflow data/integration and human authorization |
| Intervention-to-outcome/prevention measurement | Not implemented | Requires durable intervention records, observation windows and an evaluation design |

See the exact [target selections and relationship limits](DATA_AGENT_GUIDE.md#step-1---open-the-analytics-agent-and-confirm-its-source).
Source-controlled assets and user-reported working routing are not verification
of current live field/edge availability or saved/published parity.

## Important measurement distinctions

### Actual outcomes and predicted risk

A high risk score does not establish that a patient will be readmitted or that
the care they received was inappropriate. Use the model's governed outcome
measure rather than substituting a risk category for a readmission flag.

### Medication possession is not ingestion or discharge non-fill

Longitudinal PDC describes coverage/possession under its measurement rules.
It does not prove the patient took medication, took a double dose, stopped a
therapy, or failed to fill a new discharge prescription within 48 hours.
Dispensing records from two providers also do not establish lack of
communication or clinical causation.

A future non-fill detector would require a discharge order and actionable time,
a matched dispense event, an explicit observation threshold, and rules for
cancelled/transferred/substituted/discontinued prescriptions. Those are design
requirements, not hidden capabilities of the existing adherence aggregate.

### Money and causal outcomes

Billed, paid, at-risk revenue, cost and potential savings are different
measures. Use the returned governed definition and currency. Do not turn a
readmission-rate difference into penalty avoidance or ROI without a validated
economic model and appropriate study design.

Even a future completed intervention followed by no observed readmission would
not, by itself, prove that the intervention prevented the readmission.

## Questions to demonstrate now

- Compare actual readmission rate and predicted readmission risk by encounter
  type, with the population and period.
- What is average length of stay by readmission risk category, in days?
- Compare adherence rate and average PDC by available drug class/therapeutic
  area.
- For synthetic patient `<known patient ID>`, show up to 10 encounters and
  treating providers, explaining the actual path.

Replace placeholders with verified synthetic IDs. Do not manufacture a mixed
high-risk/non-adherent patient cohort if the measures or ontology cannot
support that exact filter.

## Future closed-loop extension - not deployed

An organization could separately design a workflow from a qualifying discharge
through risk review, an authorized human action, a durable intervention record
and a defined observation period. Before demonstrating it, add and verify the
necessary synthetic events, matching rules, scheduling/outreach records and
audit/approval controls.

Potential evaluation measures include time to review, outreach completion,
documented access-barrier resolution, follow-up completion and observed
utilization/readmission over a defined window. None are claimed as measured
outcomes of this repository.

## Ontology lifecycle and governance

The current Relationship design relies on the existing ontology. Migration,
graph refresh and preview/version support must be planned separately with its
owner; this walkthrough neither migrates nor recreates it. A visible entity
list or version banner does not certify working paths.

Use synthetic data and minimal identifiers. Prompt policy is not access
control, PHI enforcement or clinical validation. Production use requires an
independently designed security, privacy, regulatory and human-review posture.
