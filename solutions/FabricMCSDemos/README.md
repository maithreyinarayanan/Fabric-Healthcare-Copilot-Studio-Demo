# Fabric MCS Demos: solution onboarding

**Required Revenue Cycle Studio experience.** After the
[two-specialist Studio checks](../../lab-guide/06-connect-copilot-studio.md),
configure **Revenue Cycle Briefing Agent** and produce a reviewed
`revenue-cycle-scorecard.html`. Continue to the required
[Cowork payer-meeting deck](../../lab-guide/08-cowork-and-outcomes.md).
Quality and Pharmacy remain reference examples. Import, file skills and
approved Fabric/Outlook connections are required; actually sending email is
optional. Apply the separate validation and [cleanup](../../lab-guide/09-cleanup.md) checks.

The idea here is to let the Fabric data agent do the heavy lifting: query the
semantic model and return governed analytics. Copilot Studio then uses those
results to do something useful, like prepare a leadership briefing, create a
report or pair the analysis with another task.

If you've already set up **HealthcareAnalyticsAgent** in Fabric, these solutions
give you three Copilot Studio agents to try that pattern. The included tools are
the Analytics agent and Office 365 Outlook **Send an email (V2)**, so you can
review a report email before sending it. You can build on that with other
knowledge sources and actions as your workflow grows.

They use **HealthcareAnalyticsAgent only**. You don't need an ontology or
`HealthcareRelationshipAgent` for this walkthrough. The existing
[Healthcare Intelligence Agent setup](../../docs/reference/COPILOT_STUDIO_SETUP_GUIDE.md)
is also required for the full builder journey; the packaged agent is a
separate Analytics-only experience, not a replacement for that orchestrator.

> **Start in an approved sandbox.** Importing can publish the agents
> automatically, so check their connections and sharing settings before
> inviting anyone to use them.

Keep this demo on synthetic data. It's for exploring analytics and reporting,
not patient care, clinical recommendations or handling production PHI.

## Choose one package

| Package | Which one should I use? |
|---|---|
| [FabricMCSDemos_1_0_0_1.zip](FabricMCSDemos_1_0_0_1.zip) | **Unmanaged:** start here if you're a maker and want to explore or adjust the agents in a sandbox |
| [FabricMCSDemos_1_0_0_1_managed.zip](FabricMCSDemos_1_0_0_1_managed.zip) | **Managed:** use this for an installed trial/test; your environment and the solution's managed settings determine what you can edit |

Both contain solution **Fabric MCS Demos** (`FabricMCSDemos`), version
**1.0.0.1**, publisher **MicrosoftCSA**. The agents are the same in both packages.
Choose one version per environment and import the ZIP as downloaded.

The solutions add the Studio agents, not the Fabric backend. You'll still need
your existing data, semantic model, published Fabric agent, connections and
environment funding. We'll connect those below.

## Agent information

| Agent | Purpose and limits | Simple in-chat skill | Bundled report skill and intended output |
|---|---|---|---|
| Revenue Cycle Briefing Agent | Denial concentrations, billed/paid amounts and collection performance, preserving periods and claim volumes | `leadership-briefing` | `revenue-cycle-html-scorecard`: `revenue-cycle-scorecard.html` |
| Quality Performance Advisor | Observed readmissions, predicted risk and length of stay; predictions are not outcomes, and the composite Quality Score is not an accreditation measure | `quality-leadership-briefing` | `quality-performance-review`: `quality-review.html`, `quality-review.csv`, optional minimized evidence JSON |
| Pharmacy Adherence Advisor | Available adherence by drug class/therapeutic area; adherence rows are not distinct patients; named-drug/fill analysis requires applying and testing the expanded Analytics scope, not changing these ZIPs | `pharmacy-leadership-briefing` | `pharmacy-adherence-review`: `pharmacy-review.html`, `pharmacy-review.csv`, optional minimized evidence JSON |

Each agent has **HealthcareAnalyticsAgent** and **Send an email (V2)** under
Tools. Both run as the person using the agent, called **Invoker** or **User**
authentication. Anyone trying the demo needs access to the Fabric agent and
its data, plus their own Outlook connection. Keep that mode; using maker
credentials changes whose data access the agent uses.

These agents use the newer Microsoft/GitHub Copilot harness. Their report skills
need Python 3, access to the bundled files and downloadable file support in the
target environment. The bundled samples are just layout examples. Reports should
use the results from your Fabric agent, not those sample numbers.

Quality and Pharmacy reports include CSV and evidence JSON inside the HTML.
Review that full snapshot before sharing it. Revenue produces HTML only.

For a question -> investigation -> editable Office artifact workflow, see the
separate [Cowork role source plugins](../../cowork/README.md). They use the same
three leadership personas with native host document tools, not these bundled
report engines. The [approved Analytics expansion](../../docs/reference/DATA_AGENT_GUIDE.md)
adds recorded diagnoses, named medications and observed fills after owner
application/testing. The Studio ZIPs and their historical examples are unchanged;
their imported instructions/skills may need maker review for expanded questions.

### What the agents look like

The Build screenshots show each agent's skills and tools. Revenue and Quality
Preview show the greeting and suggested prompts. Pharmacy is still **Thinking**
in its Preview screenshot. These are a look at the experience, not completed
report or email tests. The **0 credits** display isn't a funding check.

Each agent also has an example report below, with a preview rendered from the
supplied HTML. Download the HTML and open it in your browser to explore the
full report. GitHub's file view shows the HTML source rather than rendering it.

#### Revenue Cycle Briefing Agent

![Revenue Build: leadership-briefing and revenue-cycle-html-scorecard skills, Analytics and Outlook tools](../../docs/images/copilot-studio-solutions/revenue-build.png)

![Revenue Preview: greeting and suggested prompts, no analytical result](../../docs/images/copilot-studio-solutions/revenue-preview.png)

Example report: **Payer Briefing: Medicaid Michigan (Largest Denied-Claim Volume)**

![Rendered payer briefing example: executive summary and revenue-cycle metrics](../../docs/images/copilot-studio-solutions/payer-report.png)

[Download the payer briefing HTML](examples/medicaid-michigan-payer-briefing.html).

#### Quality Performance Advisor

![Quality Build: quality-performance-review and quality-leadership-briefing skills, Analytics and Outlook tools](../../docs/images/copilot-studio-solutions/quality-build.png)

![Quality Preview: greeting and suggested prompts, no analytical result](../../docs/images/copilot-studio-solutions/quality-preview.png)

Example report: **Observed readmissions and length of stay by encounter type**

![Rendered quality review example: encounter scope, partial-evidence note and review summary](../../docs/images/copilot-studio-solutions/quality-report.png)

[Download the quality review HTML](examples/quality-review.html). Its CSV and
evidence JSON downloads are available inside the report.

#### Pharmacy Adherence Advisor

![Pharmacy Build: pharmacy-adherence-review and pharmacy-leadership-briefing skills, Analytics and Outlook tools](../../docs/images/copilot-studio-solutions/pharmacy-build.png)

![Pharmacy Preview: Thinking state and suggested prompts, no completed result](../../docs/images/copilot-studio-solutions/pharmacy-preview.png)

Example report: **Adherent-row rates sit within a 3.7-point band across therapeutic areas, with Respiratory and Endocrine lowest**

![Rendered pharmacy review example: measurement window, adherence-row scope and review summary](../../docs/images/copilot-studio-solutions/pharmacy-report.png)

[Download the pharmacy review HTML](examples/pharmacy-review.html). Its CSV and
evidence JSON downloads are available inside the report.

A **Teams + Microsoft 365** channel lets people use the agent there. It doesn't
add a Teams posting tool. These packages don't include Teams posting, calendar,
connected-record investigation or clinical action tools.

## Before you start

| You'll need | What to check |
|---|---|
| A Studio environment | An approved Dataverse environment that supports solution imports and the newer Microsoft/GitHub Copilot harness, in the same tenant as Fabric |
| Maker access and licenses | Permission to import solutions and edit agents, plus the required builder/user licenses; your environment owner can confirm the roles |
| A working Fabric agent | Populated `HealthcareDemoHLS` and published `HealthcareAnalyticsAgent`, using the semantic model only, on supported paid capacity with the required tenant AI settings |
| The right model scope | Check [Analytics source setup](../../docs/reference/DATA_AGENT_GUIDE.md#step-1---open-the-analytics-agent-and-confirm-its-source) and the [Prep for AI reference](../../docs/reference/HLS_AGENT_PREP_FOR_AI.md) with the model owner |
| Allowed tools and skills | Fabric IQ Data MCP, Outlook Send an email (V2), uploaded skills, bundled Python execution and file downloads allowed in the target |
| Credits | Available credits or approved billing coverage for the environment where you'll import the solutions |
| A small test audience | Synthetic data, approved Fabric-to-Studio data handling, and permission to send a test email to yourself |

**Already have the Fabric workspace? Reuse it.** You don't need to rerun the
launcher, regenerate data, deploy an ontology or connect the workspace to Git.
See the [Fabric prerequisites](../../docs/reference/COPILOT_STUDIO_SETUP_GUIDE.md#fabric-capacity-tenant-and-source-access)
for capacity and access details. Your administrator should also review how
Studio processes Fabric results across the services' data/geographic boundaries.

The reports can only use measures the Analytics agent supports. Missing
measurements are unavailable, not zero. For Pharmacy, check the adherence
measurement window rather than assuming a date-table filter applies. PDC is
coverage/possession, not proof that someone took their medication.

### Allow the required connectors and actions

Ask your policy administrator to check the target environment, including any
rules inherited from its environment group.

| Policy layer | Required review |
|---|---|
| Advanced connector policies (ACP) | PPAC **Security > Data and privacy > Advanced connector policies**, or environment-group **Rules**: allow **Fabric IQ Data MCP** (`shared_fabricdataagent`) and **Office 365 Outlook** (`shared_office365`), including **Send an email (V2)** (`SendEmailV2`) |
| Classic DLP | Both connectors need compatible Business/Non-business grouping, with neither the connectors nor required actions blocked |
| Both apply | Check both. Allowing a tool in ACP won't override a DLP block, or the other way around |

ACP blocks certified connectors/actions until they're allowed. For MCP, the
control applies to the **whole server**, not individual MCP tools. Outlook
action restrictions can also affect internal actions it depends on, so test
the approved scope with your administrator.

Choose **Fabric IQ Data MCP**, not Fabric IQ Ontology MCP Preview or a direct
semantic-model MCP integration. Skills, channels and authentication have
separate agent controls; these file skills aren't legacy Azure Bot Service
skills. If something's blocked or a setting isn't visible, ask the administrator
to check it rather than turning policies off or switching policy modes.

### Fund the exact environment

Make sure the environment has credits **before you test**. This harness uses
Copilot Credits during building, Preview, testing and evaluations, including
tokens and tool/MCP calls. Having a license isn't the same as having credits.

| Funding option | What your billing administrator checks |
|---|---|
| Existing prepaid credits | Available credits are allocated to this environment; if that's already covered, you don't need another plan |
| PPAC pay-as-you-go | **Licensing > Pay-as-you-go plans > New billing plan > Azure subscription**; choose the approved subscription/resource group and products including Copilot Studio; **Next > Select environments**; select the region and your environment; **Save** |
| Microsoft 365 admin center (MAC) spending policy | **Copilot > Cost Management > Configuration > Add spending policy > Resources**; choose **Resource collection > Specific environments**, select your environment, then set the approved billing method, monthly cap and alerts |

**Which one applies?** A resource-based MAC policy covering your environment
or agent takes priority over its PPAC credit allocation/billing plan. The
balances and limits don't add together. A policy scoped only to a user's
identity isn't the same as one covering the environment. PPAC still handles
usage not covered by the resource policy, so keep the existing configuration.
AI Builder credits are separate from this MAC coverage.

PAYGO supports eligible production/sandbox environments and needs approved
Azure billing access. MAC uses separate admin roles; Microsoft recommends AI
Administrator for policy management. Have the owner match the funded
environment to the one selected in Studio. Seeing a billing plan somewhere in
the tenant isn't enough. PPAC's capacity/agent views show when MAC manages it.
After linking a MAC policy, allow up to 12 minutes for it to apply, then check
consumption and limits.

## Import and connect

1. Confirm the prerequisites above with your environment owner.
2. Open [Copilot Studio](https://copilotstudio.microsoft.com), select your
   environment, then **... > Solutions > Import solution**. You can also use
   the Power Apps solution explorer. Select one downloaded ZIP and check the
   solution name, version and dependencies.
3. When prompted, map the connection references to your **target** Fabric and
   Outlook connections. There are two per agent, six altogether. If the wizard
   doesn't prompt, open the solution's connection references and check them.
4. Once import finishes, open each agent's
   **Build > Tools > HealthcareAnalyticsAgent**. Select your published
   HealthcareAnalyticsAgent in the intended Fabric workspace using the
   Fabric IQ Data MCP/OneLake picker, then try a query in Preview.
5. Open **Send an email (V2)** for each agent. Check the Outlook connection,
   Invoker/User authentication and input mappings. Keep the email review and
   explicit confirmation step.
6. Check the instructions, both skills and their bundled files. Save changes,
   then check authentication, channels and sharing settings. You may need to
   configure these after import.

## Try it in Preview

Start **New chat** in Revenue Cycle Briefing Agent. First check the data
connection, then test its briefing and HTML scorecard skills using the actual
payer/period from the verified results. Download and open the HTML and compare
it with source evidence. Quality and Pharmacy runs are reference exercises;
email sending is optional. Use tool/run details to see what actually ran.

| Try this | Example | What to look for |
|---|---|---|
| Analytics | Revenue: denial rates by provider; Quality: observed readmission rate and average length of stay; Pharmacy: adherence by available drug class | A call to your target Analytics agent, with the right measures, period, filters, units and denominators |
| In-chat briefing | Ask for a leadership briefing from those results | Findings separated from interpretations and investigation questions, without invented benchmarks or clinical advice |
| Report | Ask for the HTML scorecard/review; try CSV too for Quality/Pharmacy | Download and open the files. Compare their numbers, filters and embedded evidence with the Fabric results |
| Email | Ask to email the report to your own approved address | Review and confirm recipient, subject, body and HTML attachment, then check the received email and open the attachment |

For email, **Name** and **ContentBytes** must contain the generated file's name
and actual content in the format Outlook expects. A file path or download link
isn't the attachment. Quality/Pharmacy's `email-attachments.json` helps prepare
those entries; don't attach that payload file itself or encode the bytes twice.
Start with HTML only and add CSV/evidence JSON when requested.

If file generation fails, the in-chat briefing is diagnostic evidence, not a
substitute for the required Revenue Cycle HTML scorecard. Resolve and retest.
Attachment mapping matters only if you choose email. Don't replace missing evidence with sample data or send
an empty attachment. If a send's outcome is unclear, check Outlook and your
mailbox before retrying so you don't send duplicates.

Once the tests look right, publish your saved changes and invite a small
approved audience. Check their licenses, app/channel availability, Fabric
access and Outlook connections using the
[consumer checklist](../../docs/reference/COPILOT_STUDIO_SETUP_GUIDE.md#teams-and-microsoft-365-consumer-readiness).
Import, reports and email delivery haven't been tested in a live target as
part of this contribution; these steps are how you check your own setup.

## Troubleshooting

| If you see this | Check here |
|---|---|
| Import fails | Import log, Dataverse/harness support, licenses and missing components |
| Fabric agent missing or wrong data returned | Selected Fabric workspace, published Analytics agent, same tenant and caller access |
| Tool blocked | ACP, DLP and inherited group rules; correct Fabric server and Outlook/internal action scope |
| Preview asks for credits | Funding for this environment, available credits, cap, MAC policy priority or PPAC association, and propagation |
| Skill or download unavailable | Dedicated agent settings, bundled files, permitted execution and the runtime error |
| Email missing or attachment empty | Confirmation, action result, Name/ContentBytes mapping and recipient mailbox before retrying |
| Agents already show Published after import | Automatic publication can happen; review connections and sharing before use |
| Someone else can't use it | Their Fabric/source access, Outlook connection, licenses and app/channel access |

## Make it your own

Use these agents as a starting point. Add relevant knowledge sources to ground
the conversation, connect approved data sources outside Fabric, or add actions
that fit your team's workflow. Tailor the instructions and skills to the content
you need. Keep the source permissions in place and review new actions before
sharing the extended agent.

## Microsoft references

References checked **November 30, 2026**. Portal labels and feature availability
can vary by tenant.

- [Advanced connector policies](https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies)
- [Manage Studio costs with MAC spending policies](https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-studio-costs)
- [Set up pay-as-you-go](https://learn.microsoft.com/en-us/power-platform/admin/pay-as-you-go-set-up)
- [Microsoft Copilot harness billing and credits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-overview)
- [Fabric data agent as a Studio tool](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-microsoft-copilot-studio-tool)
- [Solution import/export](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-import-export)
- [Agent skills overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview)
- [Created files (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/created-files-overview)
