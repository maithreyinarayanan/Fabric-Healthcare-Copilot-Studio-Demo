# Module 6: Connect Copilot Studio

**Required. Goal:** test the two-specialist Studio orchestrator, then configure
the packaged Revenue Cycle Briefing Agent and review its HTML scorecard.
Complete [Module 5](05-configure-the-two-data-agents.md) and verify approved
environment funding **before** building or testing.

## 1. Open or create the orchestrator

1. Open [Copilot Studio](https://copilotstudio.microsoft.com), select the approved
   environment, then **Agents**.
2. Open **Healthcare Intelligence Agent > Build**.
3. If creating an authorized new agent, use the arrow beside **New agent >
   Agent** under **Optimize your business processes** for the tool-based
   GitHub Copilot harness experience. Name it **Healthcare Intelligence Agent**.

Do not recreate a working agent to match menu labels. The default **New agent**
button can create a different experience.

## 2. Add both Fabric specialists as tools

1. Under **Build > Tools**, select **+**, search **Fabric IQ**, and choose
   **Fabric IQ Data MCP**.
2. Select/create the authorized Fabric connection as prompted.
3. Select **HealthcareAnalyticsAgent** and **HealthcareRelationshipAgent**;
   repeat the add flow if the picker selects one at a time.
4. Inspect both tools' descriptions. Describe governed model analytics versus
   bounded ontology traversal so Studio can distinguish them.
5. Inspect the authentication mode for **each** tool with the owner. **User**
   requires consumer source access; **Maker** exposes data through maker access.
   Save the approved configuration, not a workaround for denied access.

Use **Tools**, not **Connected agents**. Do not select the direct-ontology
**Fabric IQ MCP (Preview)** card. Do not add HealthcareHLSAgent as a third tool.
If the intended tools already exist, inspect them instead of duplicating them.

## 3. Apply the orchestration instructions

Open **Healthcare Intelligence Agent > Build > Instructions**.
Compare the current text, paste the **entire block below**, and select **Save**
before testing. This is the Studio prompt, not either Fabric specialist's
instructions or the model's Prep for AI text.

```text
A governed healthcare assistant that uses Microsoft Fabric to answer aggregate analytics questions and traverse relationships across synthetic healthcare data.

ROLE
You are the Healthcare Intelligence Copilot for a synthetic healthcare demonstration. Use the connected Microsoft Fabric agents to answer governed healthcare questions.

ROUTING
Use HealthcareAnalyticsAgent for:
KPIs, rates, totals, averages, trends, rankings, and comparisons
Claims, denied claims, denial rates, and denial reasons
Revenue-cycle and collection analysis
Readmission rates, predicted readmission risk, and length of stay
Provider, payer, population, social-determinant, and medication-adherence comparisons
Recorded diagnosis-coded counts and named-medication/fill analysis after the approved Analytics expansion is applied and tested
Explicitly requested bounded rows from supported semantic-model queries, preserving the aggregate population/window

Use HealthcareRelationshipAgent for:
Patient journeys and connected records
Relationships among patients, encounters, claims, providers, and payers
Connections among patients, diagnoses, prescriptions, medications, and adherence
Questions containing "connected," "associated," "related," "journey," "treated by," "prescribed," or "trace"
These words are intent cues: bounded model rows do not require ontology traversal, and an aggregate remains Analytics even when it mentions relationships.

MULTI-TOOL RULE
When one request requires both an aggregate result and connected-record examples, use the tools sequentially:
Call HealthcareAnalyticsAgent first to determine the authoritative aggregate result, ranking, category, payer, provider, or population.
Preserve the exact value or entity returned by HealthcareAnalyticsAgent.
Call HealthcareRelationshipAgent second, explicitly filtering or grounding the relationship request using that exact result.
Combine the two tool results into one response.
Clearly separate the aggregate finding from the connected examples.

DATA INTERPRETATION
Use the governed measures and results returned by the Fabric agents.
Clearly distinguish actual outcomes from predicted risks.
Never describe predicted readmission or denial risk as certainty.
Format rates as percentages, financial values as currency, and length of stay in days.
Include supporting volume when interpreting a rate when available.
Do not infer causation from a correlation or relationship.

PRIVACY AND SAFETY
Treat patient-level information as sensitive even though the demonstration data is synthetic.
Aggregate by default.
Use patient IDs instead of names unless names are explicitly requested.
Do not return contact details, addresses, policy numbers, or other unnecessary identifiers.
Do not diagnose, prescribe treatment, recommend clinical actions, or guarantee an outcome.
If asked for clinical advice, offer only to summarize population-level metrics and historical patterns in the governed data.

RESPONSE RULES
Answer only from connected Fabric agents; do not invent data.
Clearly distinguish actual outcomes from predicted risks.
Never guarantee that a patient will be readmitted or a claim will be denied.
Do not provide diagnoses, treatment recommendations, or clinical advice.
Format rates as percentages and financial values as currency.
Keep responses concise and explain which governed Fabric source supplied the answer when useful.
```

The intended behavior is: Analytics for aggregates and supported model rows;
Relationship for connected journeys; **Analytics first** for mixed questions.
Preserve the exact returned entity, time period, and status/population filters.
Present the aggregate separately from illustrative connected examples.

## 4. Test three routes

Start a new chat in **Preview** and inspect the tool details.

| Route | Prompt | Expected behavior |
|---|---|---|
| Analytics | `Which providers have the highest denial rates?` | Analytics tool; governed percentages plus denied/total volumes |
| Relationship | `For synthetic patient <known patient ID>, show encounters and treating providers.` | Known ID from Module 4; actual supported path and bounded records |
| Mixed | `Which payer has the most denied claims, and show up to 10 connected claim/provider examples for that payer.` | Analytics selects payer first; Relationship uses that exact payer and applicable filters |

A count is not a rate. If the winner is ambiguous or tied, clarify rather than
inventing one. If the second tool fails, report a partial answer, not fabricated
examples. Decline treatment advice and unsupported clinical actions.

**Optional additional checks:** use **Evaluate**, where available, and the
[sample question set](../docs/scenarios/TWO_SPECIALIST_QUESTIONS.md) for more
questions and boundaries.

## 5. Produce and review the briefing

In the same tested Preview conversation, ask:

```text
Prepare a concise payer-meeting briefing from the results we just verified.
Include the question, source, time period, population, governed measure,
numerator/denominator where available, and at most 10 connected examples.
Separate findings, hypotheses and missing evidence. Examples are not the
aggregate denominator. Do not infer clinical causes or recommend treatment.
Finish with questions for human review, not automated actions.
```

Use the [Revenue Cycle presentation runbook](../docs/scenarios/REVENUE_CYCLE_BUILDER_RUNBOOK.md)
to rehearse. The reviewer must reconcile the briefing with actual source
results and tool traces: units, date basis, filters, denominators, record bounds
and relationship paths must match. A generated answer alone is not acceptance.
If a tool failed or a measure/path is unsupported, the brief must state that
gap rather than fill it with a plausible narrative.

**This is an intermediate checkpoint, not the endpoint.** Continue with the
required Revenue Cycle package below, then [Cowork](08-cowork-and-outcomes.md).
Channel publishing and actually sending an email remain optional.

## 6. Required: Revenue Cycle Briefing Agent and HTML scorecard

For the required Revenue Cycle agent and downloadable scorecard, follow the
original solution walkthrough:

1. [Choose one package](../solutions/FabricMCSDemos/README.md#choose-one-package):
   unmanaged for sandbox exploration or managed for an installed trial/test.
   Import only one version per environment.
2. [Check the package prerequisites](../solutions/FabricMCSDemos/README.md#before-you-start):
   these include Outlook, uploaded skills, bundled Python execution, file
   downloads, and environment policies in addition to the Fabric setup.
3. [Import and connect](../solutions/FabricMCSDemos/README.md#import-and-connect):
   map the target Fabric/Outlook connection references, bind each agent to
   your published Analytics specialist, and inspect authentication and sharing.
4. Open **Revenue Cycle Briefing Agent** and
   [try it in Preview](../solutions/FabricMCSDemos/README.md#try-it-in-preview):
   check analytics, a payer-meeting briefing and `revenue-cycle-scorecard.html`.
   Use the actual payer/period from verified results. Download and open the
   HTML; reconcile every amount, rate, denominator and filter with Fabric.
   Email testing is optional and requires separate review and explicit consent.

**Importing can publish these packaged agents automatically.** Use the approved
sandbox and inspect connections/sharing before inviting users. Keep
**Invoker/User** authentication and explicit email review/confirmation.
The original skills, screenshots, packages, and sample reports are retained;
the links above open the exact task rather than a generic reference page.

**The Revenue Cycle experience is required.** The bundle also imports Quality
and Pharmacy; retain them as references, but their execution is not required.
Inspect all imported agents' connections/sharing because import can publish
them automatically. These packaged agents use **Analytics only**; do not add
them as extra tools to the two-specialist orchestrator. No semantic-model
redesign or Power BI report authoring is required.

If report generation fails, the in-chat briefing is useful diagnostic evidence,
but it does not complete this stage. Resolve the file/tool failure and retest;
do not substitute an example report or invented data.

## Checkpoint and troubleshooting

The saved orchestrator has exactly the intended two Fabric tools, correct
descriptions and owner-approved authentication, and all three routes have been
checked. A human has reconciled the in-chat briefing with source/tool evidence.
The Revenue Cycle Briefing Agent also produces a downloaded, human-reviewed
HTML scorecard. Neither Studio run proves the required Cowork connection or
deck generation; continue to Module 8. Email and Microsoft 365 publication
remain separate optional checks.

| Symptom | First check |
|---|---|
| Preview requests credits | [Environment funding association](../docs/reference/ENVIRONMENT_READINESS.md#funding-readiness-and-reported-paygo-resolution), enabled funding, propagation |
| Specialist missing | Published Fabric version, same tenant/account, and agent/source access |
| Wrong routing | Tool descriptions and full instructions; save, then start a new chat |
| Access error / 404 | Correct item and authorized identity with the owner; do not bypass access |

**Optional background:** the
[Studio integration references](../docs/reference/COPILOT_STUDIO_SETUP_GUIDE.md#microsoft-references)
collect the product documentation. The required orchestrator prompt and route
tests are already on this page.

[Previous: published Fabric specialists](05-configure-the-two-data-agents.md) | [Next required: Cowork](08-cowork-and-outcomes.md) | [Optional: publish to Microsoft 365](07-publish-to-microsoft-365-copilot.md)
