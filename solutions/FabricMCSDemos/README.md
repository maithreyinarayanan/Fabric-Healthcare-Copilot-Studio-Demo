# Fabric MCS Demos: solution onboarding

Try three Copilot Studio agents using the existing, published
**HealthcareAnalyticsAgent** for governed healthcare analytics. Each includes
an in-chat briefing skill, a bundled HTML report skill, and Office 365 Outlook
**Send an email (V2)** for explicitly confirmed report emails.

This is a **separate packaged experience** from the manually configured
[Healthcare Intelligence Agent](../../COPILOT_STUDIO_SETUP_GUIDE.md).
These agents use **one Analytics specialist**, not the two-specialist
orchestrator. No ontology or `HealthcareRelationshipAgent` is required.

> **Before importing:** all three exported configurations request automatic
> publication (`publishOnImport=true`). Do not assume import is an inert staging
> step. Use an administrator-approved, isolated target environment and review
> audience, authentication, policies and funding first. Publication does not
> configure consumer access or prove a working integration.

Use synthetic data only. These are demonstration agents, not clinical decision
systems or a production PHI/compliance implementation. Business-style briefings
are not diagnoses, treatment recommendations, validated clinical benchmarks,
causal findings or guaranteed outcomes.

## Choose one package

| Package | Intended use |
|---|---|
| [FabricMCSDemos_1_0_0_1.zip](FabricMCSDemos_1_0_0_1.zip) | Unmanaged: maker exploration in an isolated authoring environment |
| [FabricMCSDemos_1_0_0_1_managed.zip](FabricMCSDemos_1_0_0_1_managed.zip) | Managed: installed trial/test in an appropriate approved environment; customization may be restricted |

Both contain solution **Fabric MCS Demos** (`FabricMCSDemos`), version
**1.0.0.1**, publisher **MicrosoftCSA**. Download one intact ZIP; do not unpack,
edit or recompress it for import. Install only one variant per target, not both
as parallel installations. They contain the same agent capabilities; the choice
is about lifecycle and customization. If managed bindings cannot be changed,
obtain a configurable export from its owner or use unmanaged in a separate
approved authoring environment. Do not force an unsupported conversion.

The supplied ZIPs are preserved byte-for-byte. SHA-256:

```text
FabricMCSDemos_1_0_0_1.zip
ccbab5774750f8338e9f88bed489e752affbb01fb76e3204d34f630d1cc532ff
FabricMCSDemos_1_0_0_1_managed.zip
2938557b6935e90f8b7f6e92647e7cb4280878e4a07a20d0a430c082e7e8d877
```

These packages do **not** provision Fabric capacity, data, pipelines, semantic
models, Fabric agents, credits, billing plans, connector policies or credentials.
They retain source-resource bindings that must be checked and rebound.
An intact ZIP or successful import is not a successful runtime test.

## Agent information

| Agent | Purpose and limits | Simple in-chat skill | Bundled report skill and intended output |
|---|---|---|---|
| Revenue Cycle Briefing Agent | Denial concentrations, billed/paid amounts and collection performance, preserving periods and claim volumes | `leadership-briefing` | `revenue-cycle-html-scorecard`: `revenue-cycle-scorecard.html` |
| Quality Performance Advisor | Observed readmissions, predicted risk and length of stay; predictions are not outcomes, and the composite Quality Score is not an accreditation measure | `quality-leadership-briefing` | `quality-performance-review`: `quality-review.html`, `quality-review.csv`, optional minimized evidence JSON |
| Pharmacy Adherence Advisor | Available adherence by drug class/therapeutic area; adherence rows are not distinct patients; named-drug and prescription-fill analytics are not enabled in the selected Analytics schema | `pharmacy-leadership-briefing` | `pharmacy-adherence-review`: `pharmacy-review.html`, `pharmacy-review.csv`, optional minimized evidence JSON |

Every agent has **HealthcareAnalyticsAgent** and **Send an email (V2)** under
Tools, with two connection references per agent (six total). Fabric uses
`shared_fabricdataagent` / `InvokeMCP`; Outlook uses `shared_office365` /
`SendEmailV2`. Both tools specify **Invoker** (caller) authentication in the
exports. Each actual user needs approved Fabric/source access and an Outlook
connection; do not switch to maker credentials to bypass denied access.

The newer Microsoft/GitHub Copilot harness is identified in these exports by
`CLICopilotRecognizer`. Report bundles require Python 3, bundled file access and
artifact delivery where supported and permitted. Their sample inputs are
explicitly fictional renderer fixtures, **not Fabric evidence**. Skills describe
intended behavior; no cloud import, generated report or email delivery was
verified by this contribution.

Quality and Pharmacy HTML embeds CSV and evidence JSON downloads: sharing the
HTML shares that entire snapshot, even without separately attaching JSON.
Review all included fields for the audience. Revenue's bundled renderer produces
HTML only; a CSV pack is not promised for that agent.

### Supplied Build and Preview views

These user-supplied screenshots are cropped to remove browser chrome, source
URLs, unrelated tabs and account/navigation margins. Build views show the
source agents' published badge, skills and tools; they do not prove target
import success. Revenue and Quality Preview show greetings/suggested prompts;
Pharmacy Preview shows **Thinking**, not a completed answer. The visible
**0 credits** readout does not establish environment funding or free usage.

#### Revenue Cycle Briefing Agent

![Revenue Build: leadership-briefing and revenue-cycle-html-scorecard skills, Analytics and Outlook tools](../../docs/images/copilot-studio-solutions/revenue-build.png)

![Revenue Preview: greeting and suggested prompts, no analytical result](../../docs/images/copilot-studio-solutions/revenue-preview.png)

#### Quality Performance Advisor

![Quality Build: quality-performance-review and quality-leadership-briefing skills, Analytics and Outlook tools](../../docs/images/copilot-studio-solutions/quality-build.png)

![Quality Preview: greeting and suggested prompts, no analytical result](../../docs/images/copilot-studio-solutions/quality-preview.png)

#### Pharmacy Adherence Advisor

![Pharmacy Build: pharmacy-adherence-review and pharmacy-leadership-briefing skills, Analytics and Outlook tools](../../docs/images/copilot-studio-solutions/pharmacy-build.png)

![Pharmacy Preview: Thinking state and suggested prompts, no completed result](../../docs/images/copilot-studio-solutions/pharmacy-preview.png)

A **Teams + Microsoft 365 channel is not a Teams posting action**. These
packages do not add Teams posting, calendar, connected-record investigation,
prescribing or clinical action tools.

## Prerequisites and administrator checklist

| Gate | Confirm before import or testing |
|---|---|
| Target environment | Same-tenant, Dataverse solution-capable Copilot Studio environment supporting the newer Microsoft/GitHub Copilot harness; approved isolated sandbox/production target, not an assumed default/trial |
| Permissions and licenses | Authorized solution import and agent maker/edit access, applicable builder/user licenses, and approved consumer rights; confirm the required security roles with the environment owner |
| Fabric foundation | Populated `HealthcareDemoHLS`, published functioning semantic-model-only `HealthcareAnalyticsAgent`, supported paid capacity and required tenant AI settings |
| Model scope | Owner-approved AI schema and measures; follow [Analytics source setup](../../DATA_AGENT_GUIDE.md#step-1---open-the-analytics-agent-and-confirm-its-source) and [Prep for AI reference](../../HLS_AGENT_PREP_FOR_AI.md), not the legacy combined SQL/DAX agent |
| Connector policy | Exact Fabric IQ Data MCP server and Outlook connector/action allowed by every applicable policy |
| Skills/files | Target supports and permits uploaded agent skills, bundled Python execution and created-file downloads; ask the administrator about dedicated agent controls, separately from connector policy |
| Funding | Actual target environment has approved available Copilot Credits/billing coverage before building, Preview, tests or evaluations |
| Governance | Synthetic data, isolated audience, approved cross-service handling and permission for a self-addressed email test |

**Reuse the existing Fabric workspace. Do not rerun the launcher, regenerate
data, deploy an ontology or connect the workspace to Git for this onboarding.**
The [Fabric prerequisites](../../COPILOT_STUDIO_SETUP_GUIDE.md#fabric-capacity-tenant-and-source-access)
apply to Analytics; Relationship-specific steps do not. Fabric results can be
processed outside Fabric's compliance/geographic boundary in Studio.

Missing measures are **unavailable, not zero**. Skills do not create missing
source fields, targets or benchmarks. For Pharmacy, verify the adherence
measurement window; do not assume a general date-table filter constrains that
aggregate. PDC describes coverage/possession, not proof of medication ingestion.

### Allow the required connectors and actions

Have the policy administrator inspect the target environment and inherited
environment-group rules. Do not disable governance to run the demo.

| Policy layer | Required review |
|---|---|
| Advanced connector policies (ACP) | PPAC **Security > Data and privacy > Advanced connector policies**, or environment-group **Rules**: permit the exact **Fabric IQ Data MCP** server (`shared_fabricdataagent`) and **Office 365 Outlook** (`shared_office365`), including approved **Send an email (V2)** action scope |
| Classic DLP | Required connectors must not be blocked and must have compatible Business/Non-business grouping; required actions must not be blocked |
| Mixed mode | The most restrictive applicable ACP **and** classic DLP restrictions win; an allow in one does not override a block in another |

ACP defaults certified connectors/actions to deny unless allowed. Ordinary
connector actions can be restricted, but MCP control is **server-level**, not an
individual MCP-tool allowlist. Do not claim ACP can allow only `InvokeMCP`
while blocking other tools on the same MCP server. Restricted Outlook actions
can also depend on internal actions; have the administrator review and pilot
the approved scope rather than broadly enabling every action.

Use **Fabric IQ Data MCP**, not Fabric IQ Ontology MCP Preview or an unrelated
direct semantic-model MCP integration. Dedicated agent controls for skills,
channels and authentication are separate from ACP. Bundled Markdown/file skills
are not legacy Azure Bot Service external skills. If a required control is
absent in your UI, ask the administrator; do not migrate to ACP-only or broaden
permissions just to get past the error.

### Fund the exact environment

The newer harness consumes Copilot Credits for tokens, tools/MCP and the
harness, including **building, Preview, testing and evaluations**, not only
after publication. A license or a policy record alone does not supply funds.

| Coverage path | Authorized administrator steps |
|---|---|
| Existing prepaid credits | Confirm available credits allocated to this environment and current management ownership; do not buy another plan if approved coverage already suffices |
| PPAC pay-as-you-go | **Licensing > Pay-as-you-go plans > New billing plan > Azure subscription**; select approved subscription/resource group and Power Platform products including Copilot Studio; **Next > Select environments**; choose the exact eligible region/environment; **Save** |
| Microsoft 365 admin center (MAC) spending policy | **Copilot > Cost Management > Configuration > Add spending policy > Resources**; choose **Resource collection > Specific environments** (labels can vary), the actual environment, approved available billing method, monthly cap and alerts; review and create |

A **resource-based MAC spending policy** covering the environment or agent
takes precedence over PPAC credit allocations/linked billing plans for the
covered usage. These are not additive "and/or" balances or spending limits.
Identity-only policies are not environment resource coverage. Verify scope and
management ownership; PPAC controls still apply to uncovered usage. Do not
delete existing PPAC configuration or assume automatic tenant-wide migration.
MAC resource-based policies do not cover AI Builder credits; do not assume an
added AI Builder prompt/tool shares this coverage.

PAYGO needs eligible production/sandbox environments, authorized billing/Azure
access and spending approval. MAC roles are separate (Microsoft recommends AI
Administrator for management). Compare the actual environment ID privately
with Studio's switcher: **a tenant Billing Plans count alone is not proof of
association**. PPAC's capacity/agent views indicate MAC management ownership.
Allow for propagation (MAC documentation says up to 12 minutes after linking);
do not blindly repeat setup. Monitor consumption and limits. No fixed costs,
free usage or Azure commitment eligibility are promised.

## Import and connect

1. **Review target readiness and auto-publication risk** with its owner before
   import. Confirm funding, policies, synthetic source access and narrow audience.
2. Open [Copilot Studio](https://copilotstudio.microsoft.com), select the
   approved environment, then **... > Solutions > Import solution**. The Power
   Apps solution explorer is an alternative. Choose **one** intact ZIP, review
   name/version, dependencies and options actually shown. Stop on unresolved
   dependencies; supported harness/features and managed editability are not
   guaranteed by ZIP integrity.
3. Follow the import wizard's connection-reference prompts with approved
   **target** Fabric and Outlook connections. Review all six references.
   Inspect import status/logs; download the failure log if offered. If prompts
   are absent, inspect solution connection references, not assumed source access.
4. Open each imported agent's **Build > Tools > HealthcareAnalyticsAgent**.
   Where editable, reconnect/select the intended **published target** agent:
   Fabric IQ Data MCP opens the OneLake agent picker. Confirm **both workspace
   and artifact/item bindings** resolve to the intended target.
5. Inspect **Send an email (V2)** for each agent: approved target Outlook
   connection, Invoker/User authentication and actual input mappings. Retain
   the workflow's recipient/body/attachment review and explicit confirmation.
6. Inspect instructions, both skills and bundled files per agent, save any
   authorized changes, and review actual publication, authentication, channels
   and audience before tests. Some properties/channel settings may need
   configuration after import; source screenshots are not target configuration.

**Critical rebinding caveat:** the exports contain source `workspaceObjectId`
and `artifactObjectId` values in the Fabric tool. Remapping a connection
reference changes credentials but does **not necessarily** change the Fabric
item. A matching display name is not proof of binding. Check saved tool/run
configuration privately and query the known target. If managed properties or
blocked unmanaged customizations prevent rebinding, stop and obtain a suitable
configurable package; do not edit the ZIP or promise arbitrary tool changes.

Microsoft's general Studio solution import article currently describes the
standard harness. Use it for the solution-explorer workflow, **not** as a
compatibility guarantee for these newer-harness bundles. Inspect actual import
dependencies and target behavior. No live environment deployment was performed
for this contribution.

## Validate before broader sharing

After funding/access approval, start **New chat** in Preview for each agent.
Inspect tool/run details where available, not just plausible prose.

| Stage | Bounded test | Pass criteria |
|---|---|---|
| Analytics | Revenue: denial rates by provider; Quality: observed readmission rate and average length of stay; Pharmacy: adherence by available drug class | Actual target Analytics call; supported measures, filters, period, units and denominators; missing evidence explicit |
| In-chat brief | Request the agent's leadership briefing for those results | Facts separated from interpretations and investigation questions; no clinical recommendations or invented benchmarks |
| Bundled report | Request the HTML scorecard/review; Quality/Pharmacy also supporting CSV | Real downloadable files; inspect HTML/CSV numbers, filters and embedded evidence against actual tool results, never bundled samples |
| Confirmed email | Request email only to your own approved address; review and explicitly confirm recipient, subject, body and HTML attachment | Approved Outlook `SendEmailV2` invocation with actual report bytes; inspect received message/attachment separately before claiming delivery |

Verify Outlook attachment **Name** and **ContentBytes** match the actual generated
file and the encoding the action expects. A local path, download URL or model
claim is not attachment content. Quality/Pharmacy's `email-attachments.json`
contains payload entries; it does not send email and is not itself the report
attachment. Default to approved HTML only; add CSV/evidence JSON only when
requested. Do not double-encode bytes or attach samples/code.

If execution, downloads or file-content binding fail, surface the actual error
and distinguish an in-chat brief from a delivered report. Do not send an empty
attachment, substitute fixture data or invent a download link. Tool submission
is not recipient delivery; inspect action outcome and received files before
any approved retry to avoid duplicate email.

Only after owner validation, intentionally publish approved changes and share
with a narrow approved audience; import may already have published a version.
Review consumer licenses, app approval, channel availability and each caller's
source/Outlook rights separately. The [consumer prerequisites](../../COPILOT_STUDIO_SETUP_GUIDE.md#teams-and-microsoft-365-consumer-readiness)
are a reference, not proof that these packages are already shared.

## Troubleshooting

| Symptom | Check |
|---|---|
| Import dependency/harness error | Actual import log, Dataverse eligibility, newer-harness/features, licenses and managed properties; request a complete compatible export if needed |
| Missing agent or wrong data | Published target Analytics agent, same tenant/caller access, both saved workspace/item bindings; source IDs can survive connection remapping |
| Tool blocked | ACP plus applicable DLP/group rules; correct Fabric server and approved Outlook/internal action scope, not policy disabling |
| Preview/build requests credits | Exact resource coverage, available funds, spending cap, MAC ownership/precedence or PPAC association and propagation |
| Skills/files unavailable | Dedicated agent controls, permitted bundled execution, intact skill files and actual runtime errors; do not invent a report link |
| Managed tool cannot be changed | Managed properties and target customization policy; obtain a configurable export or separate isolated unmanaged authoring target |
| Email missing/empty attachment | Explicit confirmation, action outcome, actual Name/ContentBytes mapping and recipient mailbox; no blind retries |
| Unexpected published state | Export requests publish-on-import; owner reviews version, authentication, audience and channel access |
| Another user cannot run it | Their Invoker Fabric/source rights, Outlook connection, channel/app rights and licenses; no maker-identity bypass |

## Microsoft references

Official references checked **November 30, 2026**. Portal labels and availability
can vary by tenant; export/screenshot inspection is not cloud acceptance.

- [Advanced connector policies](https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies)
- [Manage Studio costs with MAC spending policies](https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-studio-costs)
- [Set up pay-as-you-go](https://learn.microsoft.com/en-us/power-platform/admin/pay-as-you-go-set-up)
- [Microsoft Copilot harness billing and credits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-overview)
- [Fabric data agent as a Studio tool](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-microsoft-copilot-studio-tool)
- [Solution import/export workflow (standard-harness scope)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-import-export)
- [Agent skills overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview)
- [Created files (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/created-files-overview)
