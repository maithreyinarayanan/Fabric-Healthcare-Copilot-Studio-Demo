# Copilot Studio Setup Guide

Connect the two existing Fabric data agents to **Healthcare Intelligence Agent**,
paste its orchestration instructions, and test the experience before publishing
to **Teams + Microsoft 365**.

Complete
[Fabric Data Agent setup](DATA_AGENT_GUIDE.md) before connecting the tools.
Both data agents must be **tested and published** after model Prep for AI and
ontology inspection. Complete Studio tool/routing tests before channel publication.
No separate search deployment, workspace Git connection or ontology migration
is needed for this path.

**Follow the Revenue Cycle story in this Healthcare agent.** Use the
[scenario runbook](../scenarios/REVENUE_CYCLE_BUILDER_RUNBOOK.md) for sample
questions, supported connected examples and a reviewed in-chat briefing.
Revenue Cycle is not another required Studio agent.

The original [packaged Studio examples](../../solutions/FabricMCSDemos/README.md)
retain Rafael's prompts, report skills, screenshots and import walkthrough.
They are separate references, not required imports or evidence that the
Healthcare Intelligence Agent has HTML/Outlook tools.

## Prerequisites and funding

### Starting with no Fabric or Studio setup

Complete the [prerequisite checklist](../../lab-guide/00-prerequisites.md) once.
For provisioning, use the administrator's
[environment setup steps](ENVIRONMENT_READINESS.md#starting-with-no-fabric-or-studio-setup).

### Fabric capacity, tenant and source access

Both data agents must be published and working in Fabric with approved source
access. The [capacity and tenant checks](ENVIRONMENT_READINESS.md#fabric-capacity-tenant-and-source-access)
are kept in the administrator reference.

### Studio maker and environment readiness

Select your approved environment and confirm maker/edit access and the
integration's builder entitlements. Use the
[environment checklist](ENVIRONMENT_READINESS.md#studio-maker-and-environment-readiness)
if these are missing.

### Funding readiness and reported PAYGO resolution

Building and Preview can consume credits. Have the administrator verify
funding for this exact environment; the
[billing-plan association procedure](ENVIRONMENT_READINESS.md#funding-readiness-and-reported-paygo-resolution)
is documented separately.

### Teams and Microsoft 365 consumer readiness

Before sharing, test the published version with the intended user.
[Consumer access checks](ENVIRONMENT_READINESS.md#teams-and-microsoft-365-consumer-readiness)
cover licensing, app policies, and source permissions.

## Step 1 - Open the existing Studio agent

1. Go to **Copilot Studio**, select the intended environment, then **Agents**.
2. Open **Healthcare Intelligence Agent** and select **Build**.
3. Confirm you are editing the intended existing agent.

If creating a separate, authorized agent instead, Microsoft's tool-based guide
uses the arrow beside **New agent > Agent** under **Optimize your business
processes**. Name it **Healthcare Intelligence Agent**. Do not recreate the
working agent just to match screenshots; the default New agent button can use
a different experience.

**Expected result:** the agent's **Build** page is open. The user's UI showed
**GPT 5 Chat**, **Memory off**, and **Teams + Microsoft 365**. These are observed
settings, not a universal model-availability promise; don't change a working
model or channel merely to follow this guide.

## Step 2 - Add the two Fabric agents as tools

The user-observed path is:

1. On **Build**, find **Tools** and select **+**.
2. In **Add a tool**, search for **fabric**.
3. Select **Fabric IQ Data MCP**.
4. On the Microsoft-developed MCP server card, select **+ Add**.
5. In **Select an agent to connect**, select **HealthcareAnalyticsAgent** and
   **HealthcareRelationshipAgent**.
6. Confirm that **both agents appear under Tools** on the Build page.

**Do not choose `Fabric IQ MCP (Preview)` under Fabric IQ Ontology MCP.**
That is a different direct-ontology integration, not the demonstrated path
for connecting the two published Fabric agents.

The picker also showed HealthcareHLSAgent and ClaimsRevenueAgent; do not add
them for this two-tool design. These agents belong under **Tools**, not
**Connected agents**. Connection dialogs can vary by tenant/UI; use the approved
account and follow the prompts actually displayed rather than inventing fields.
If both tools are already present, inspect them rather than adding duplicates.

**Expected result:** exactly the intended Analytics and Relationship tools are
available to the orchestrator. Merely seeing a tool does not verify its saved
connection, source permissions or runtime results. Microsoft's guide documents
User and Maker authentication modes; inspect whichever mode the real connection
uses with the owner. Don't silently change identity or use Maker access as a
workaround for denied source access.

## Step 3 - Paste the orchestrator instructions and save

In **Build > Instructions**, compare the current text and paste the complete
block below, then select **Save**. It preserves the supplied November 17
orchestration with November 30 additions for the approved expanded Analytics
scope and the distinction between bounded model rows and ontology journeys.
The original baseline remains in Git history; no live Studio edit is implied.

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

**Expected result:** the saved instructions route analytical questions to
Analytics, relationship questions to Relationship, and mixed questions
sequentially to both. The routing words are intent cues, not a deterministic
keyword engine. Instructions do not add model measures or ontology edges.

## Step 4 - Test Analytics, Relationship and a mixed request

After **Save**, open **Preview** and start **New Chat**. Run bounded synthetic
tests; inspect tool/run details where exposed instead of trusting a plausible
answer alone.

| Test | Prompt | Expected behavior, not fixed data |
|---|---|---|
| Analytics | `Which providers have the highest denial rates?` | Calls Analytics; ranked percentages plus denied/total claim volumes and leading category from governed results |
| Relationship | `For synthetic patient <known patient ID>, show encounters and treating providers.` | Replace the placeholder with an operator-verified synthetic ID; calls Relationship, explains the actual path and returns no more than 10 records unless more requested |
| Mixed | `Which payer has the most denied claims, and show up to 10 connected claim/provider examples for that payer.` | Analytics first; exact returned payer and applicable filters passed to Relationship; aggregate and examples presented separately |

For mixed questions, check the exact returned entity/value rather than an
approximate name. Preserve any requested period/status scope. A denied-claim
count is not a denial rate; examples are not the complete population. If a
ranking is tied or ambiguous, clarify the selection rather than inventing a
single winner. If a tool fails or a path is unsupported, report the limitation
instead of claiming a complete mixed answer.

**Expected result:** the right tools are used and grounded results remain
distinct. The Analytics prompt previously succeeded according to the user;
these guides supply no fabricated patient, payer, ranking or expected number.
Use **Evaluate**, where available, for additional questions before publication.

## Step 5 - Publish to Teams and Microsoft 365 when authorized

For the documented tool-based experience:

1. Select **Publish**.
2. In **Agent published**, select **Teams + Microsoft 365** and enable its
   channel checkbox.
3. Under **Turn on Microsoft 365**, select **Make agent available in Microsoft
   365 Copilot**.
4. Select **Save and publish**.
5. From the channel's **Agent preview** card, use **See agent in Teams** and
   **See agent in Microsoft 365**. Test each with the intended user.

**Expected result:** the approved version is published to the enabled channels.
Publishing is not the same as tenant app availability, administrator approval,
installation or underlying Fabric access. Check those separately; when using
User authentication each consumer needs access to the Fabric agents and their
sources.

The older connected-agent preview has different channel support. This guide
uses **Fabric IQ Data MCP as a tool**, not that older path. Microsoft 365's
built-in **Fabric IQ** capability is also distinct from this custom Studio
agent. No Cowork channel or direct invocation is configured by these steps.

## Troubleshooting

| Problem | Next check |
|---|---|
| Wrong Fabric card selected | Choose **Fabric IQ Data MCP**, not the direct-ontology **Fabric IQ MCP (Preview)** |
| One of the two agents is missing | Check published state, selected tenant/account and agent/source access; don't create a duplicate |
| No tool call or wrong routing | Confirm both under **Build > Tools**, saved instructions and the configured tool descriptions; save and start a new chat |
| Preview requests credits | Verify [funding readiness](#funding-readiness-and-reported-paygo-resolution), actual environment association, enabled plan and propagation; then start New Chat |
| Fabric access error or 404 | Confirm the exact item and approved account with the owner; don't bypass access or retry identities |
| Analytics works but relationship doesn't | Check the actual ontology path/bindings; don't invent a connection or migrate automatically |
| Preview works but Teams/M365 doesn't | Check published version, individual channel toggles, user access and tenant app availability |

Keep private captures under gitignored `.local\`. Prompt privacy rules and memory
settings are not security controls. Exact source/connection configuration,
full model field selections, ontology traversal evidence and draft/published
parity require comparison in the actual environment.

## Microsoft references

Checked November 17, 2026:

- [Fabric data agent as a Studio tool, editor and publication steps](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-copilot-studio-tool)
- [PAYGO setup and environment association](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-set-up)
- [Newer-harness usage-based billing](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/billing-credit-overview)
- [Agent availability and assignment](https://learn.microsoft.com/microsoft-365/copilot/agent-essentials/agent-lifecycle/agent-availability)
- [Fabric enablement and admin navigation](https://learn.microsoft.com/fabric/admin/fabric-switch)
- [Fabric capacity and individual Power BI licensing](https://learn.microsoft.com/fabric/enterprise/licenses)
- [Create a Fabric workspace and check workspace type/capacity](https://learn.microsoft.com/fabric/fundamentals/create-workspaces)
- [Create or select a Studio environment](https://learn.microsoft.com/microsoft-copilot-studio/environments-first-run-experience)
- [Power Platform environment roles](https://learn.microsoft.com/power-platform/admin/environments-overview)
