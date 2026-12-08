# Module 0: Readiness, permissions and costs

**Required.** Deploy synthetic data in **your own Microsoft tenant**. Use
approved resources and your organization's administrators; you need neither
private-repository access nor assistance from the original author.
This is a demo/learning candidate, not a production or PHI environment.

## Required versus optional

The required Revenue Cycle route includes **Copilot Studio and Cowork**. Finish
with a reviewed **Studio HTML scorecard** and **Cowork six-slide payer-meeting
deck**, after the two-specialist Studio checks. Solution import, supported file
skills and Cowork Fabric IQ/PowerPoint tools are required. The package also
requires approved Outlook connection/policy setup; actually sending email is
optional. Channel publication, Power BI report authoring and RTI are optional.

| Gate | Required check | Customer owner if missing |
|---|---|---|
| Identity | Organizational account in the intended tenant; same tenant/account for Fabric and Studio setup | Identity administrator |
| Fabric capacity | Active approved paid F capacity, or applicable P capacity with Fabric enabled, assigned to the workspace | Capacity/subscription administrator |
| Deployment target | Dedicated new empty workspace, containing only the imported launcher; source route expects workspace Admin/Member access | Workspace administrator |
| Runtime/network | Python 3.10-3.12 for the pinned launcher package; Fabric/Spark tooling present; allowed PyPI, GitHub API/raw/archive and Fabric endpoints | Fabric/network administrator |
| Fabric features | Item creation, data agents, ontology/graph and applicable AI settings enabled for the builder; supported region and approved cross-geo processing/storage where required | Fabric tenant administrator |
| Model preparation | Appropriate Power BI author entitlement and edit access for model Prep for AI; applicable Read/Build and source rights | Licensing/model administrator |
| Agents | Create/edit/publish rights; read access to selected semantic model/ontology and their sources; intended-user access tested | Workspace/data owner |
| Studio | Required builder/manager licenses, Microsoft 365 Copilot entitlement listed by the tool integration, an eligible approved environment and maker/agent-edit rights | Licensing/Power Platform administrator |
| Tools/policies | Fabric IQ Data MCP allowed by applicable advanced connector policies and DLP; approved User/Invoker connection | Power Platform policy administrator |
| Studio funding | Credits or approved usage billing covering the **actual environment** before building/testing | Environment/billing administrator |
| Revenue Cycle package | Dataverse solution-import rights, compatible harness, bundled Python/file skills and downloads, mapped Fabric/Outlook connections; inspect automatic publication and sharing | Power Platform/environment administrator |
| Cowork and PowerPoint | Microsoft 365 Copilot entitlement, enabled Cowork/custom plugins, authorized Fabric IQ and PowerPoint tools, approved usage funding and spending policy | Microsoft 365/licensing/billing administrator |

These are role/feature gates, not a request for tenant-wide administrator access.
Check actual item/API permission requirements and scope grants to the demo.
Deployment Admin/Member does not mean every later consumer needs that role.
Fabric tokens do not grant permissions the signed-in user lacks.

### Capacity and licensing distinctions

- The [Fabric-to-Studio tool guidance](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-copilot-studio-tool)
  lists **paid F2+ or P1+ with Fabric enabled**. Eligibility does not establish
  that the full deployment fits F2. **F8 is a source example**, not a tested
  sizing recommendation for this candidate.
- **F64 is not universally required.** Power BI author/viewer licensing is
  separate: below F64, viewers ordinarily need Pro/PPU or an applicable trial;
  F64+ permits appropriately authorized Free viewers. Confirm your scenario
  against [current licensing](https://learn.microsoft.com/fabric/enterprise/licenses).
- A Fabric trial, PPU, E3/E5, or a Copilot license alone does not supply every
  capacity, user entitlement and usage-funding requirement. Do not promise
  trial eligibility for paid-capacity integrations.
- Studio building, Preview, testing and evaluations can consume credits under
  the documented Microsoft Copilot harness **before publication**. Having a
  license or seeing a billing plan somewhere in the tenant does not confirm
  that this environment is funded.
- This package's declared Python range is not a tested Fabric runtime matrix.
  Record the actual runtime and dependency versions in the validation log;
  do not bypass metadata with `--ignore-requires-python`.

## Approve costs before running

There is **no flat or guaranteed free lab price**. Have the billing owner fill
in a private worksheet using current regional/contract rates:

| Cost component | Record and control |
|---|---|
| Fabric capacity | SKU, region, rate and active usage; observe Capacity Metrics and billing; avoid sizing from eligibility alone |
| Storage | OneLake and any applicable additional storage, retained files/copies and soft-delete/retention behavior |
| User subscriptions | Required Power BI, Studio and Copilot entitlements; avoid double-counting existing licenses |
| Studio usage | Approved credits/billing method, environment association, usage limits and observed token/tool consumption |
| Cowork/Office usage | Required Cowork, Fabric IQ and PowerPoint usage, licensing and spending policy; package Outlook connection requirements |
| Selected extensions | Additional email, channel, RTI or other applicable meters; do not assume the required route funds them |

Do not double-count Fabric workloads already covered by capacity. Use current
[Fabric pricing](https://azure.microsoft.com/pricing/details/microsoft-fabric/)
and [Studio billing guidance](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/billing-credit-overview),
not historic screenshots. Keep spending approval, owner and stop conditions
in your private run log. Budgets/alerts are **not guaranteed hard spend caps**.

Stop failing/retrying jobs before further tests. Pause only a **dedicated**
eligible capacity with its owner's approval; pausing can settle accumulated/
smoothed usage and does not remove stored data or stop separate service bills.
Deleting a workspace does not cancel subscriptions or Studio funding.
Read [cleanup](09-cleanup.md) before provisioning, not only after the demo.

## Authentication and data handling

GitHub is an anonymous public-code download. **Leave `GITHUB_TOKEN` empty.**
Fabric uses the signed-in Microsoft identity; Studio tools have separate
connections. Never copy a Fabric bearer token into GitHub configuration.

Default to approved **User/Invoker** authentication: consumers need their own
agent/source rights. Maker authentication uses the maker's access and requires
a separate explicit audience review; never switch modes to bypass a denial.
Approve cross-service/geographic data processing even though records are
synthetic. Prompt instructions and AI-schema exclusions are not access controls.

## Studio package and Cowork readiness

<a id="3-check-microsoft-365-and-cowork-readiness"></a>
<a id="optional-readiness"></a>

The selected Revenue Cycle Studio package and Cowork workflow are required.
Their independent connections and funding must be checked before either run.

| Required experience | Additional gate |
|---|---|
| Revenue Cycle Studio | Dataverse solution-import rights, harness compatibility, approved bundled Python/file tools and target Fabric/Outlook connection mapping |
| Revenue Cycle Cowork | Microsoft 365 Copilot license, Cowork availability/enablement and usage billing/spending policy, custom-plugin permission, authorized Fabric IQ and PowerPoint tools |

### Optional extensions

| Extension | Additional gate |
|---|---|
| Email | Own approved Outlook connection/action, synthetic self-test, recipient/body/attachment review and explicit send confirmation |
| Microsoft 365/Teams | Consumer entitlement, published version, app/channel approval and intended-user source rights |
| RTI | Supported Eventhouse/KQL/streaming features, capacity headroom, approved usage and extension-specific stop/cleanup procedure |

You may skip these optional extensions, not Studio or Cowork. A personal Azure subscription is unnecessary
when your organization supplies approved capacity and environment funding.
See the [administrator readiness reference](../docs/reference/ENVIRONMENT_READINESS.md)
for provisioning/funding detail; its reported procedures are not live validation.

**Checkpoint:** identify your approved target, capacity/runtime, own administrators
and spending boundary. Resolve each service's missing gate before using it.

[Back to overview](../README.md) | [Next: deploy Fabric](01-deploy-fabric.md)
