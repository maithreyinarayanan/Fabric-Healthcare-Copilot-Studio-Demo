# Environment readiness and funding

Administrator reference for the [prerequisite checklist](../../lab-guide/00-prerequisites.md).
Use the checklist as the learner entry point; use the procedures below when
an owner needs to provision or troubleshoot an environment. This preserves
the supplied setup history; observed portal labels are not universal.

## Starting with no Fabric or Studio setup

Employment or a Microsoft 365 sign-in does not automatically supply Fabric
capacity, workspace access, Studio maker permissions or credits. **Reuse
approved resources if they exist**; do not buy capacity or create billing
resources just to follow this guide.

| Gate | What you can check | What the appropriate owner/admin must arrange if missing |
|---|---|---|
| Work account/tenant | Sign in to Fabric and Studio with the intended organizational account; confirm the selected directory/tenant | Account entitlements and the correct tenant; don't substitute another identity to bypass access |
| Fabric enabled | Open [Fabric](https://app.fabric.microsoft.com); locate the intended workspace under **Workspaces** | Fabric admin reviews **OneLake catalog > Govern > Configurations > Tenant settings > Users can create Fabric items**, including permitted groups and required AI settings |
| Paid Fabric capacity | In the workspace, open **Workspace settings > Workspace type**; ask the owner if settings are not visible | Capacity owner confirms the active capacity/name/SKU/region and assignment. If none exists, subscription owner follows [Create Fabric Capacity](https://learn.microsoft.com/fabric/enterprise/buy-capacity) in Azure only with cost approval |
| Empty workspace if building the foundation | **Workspaces > New workspace**, name, **Apply** if you have permission | Owner authorizes deployment access and approved capacity assignment; otherwise ask them to create it. Existing backend users skip deployment |
| Report author/viewer access | Open the intended report; confirm your assigned Power BI license with the license administrator | Appropriate author/consumer license and workspace/item permissions, separately from capacity |
| Studio access and environment | Open [Studio](https://copilotstudio.microsoft.com); use the top environment switcher and note its exact name | Licensing admin assigns required entitlements; environment admin grants approved maker/agent-author and agent-edit access, not tenant-wide admin |
| No suitable Studio environment | Ask the owner for the approved environment; don't assume the default/trial is appropriate | In [PPAC](https://admin.powerplatform.microsoft.com), **Manage > Environments > New** creates an environment when authorized. Admin chooses supported region/type, security/Dataverse requirements and funding; refresh after provisioning |
| Azure subscription/resource group for PAYGO | If authorized, Azure portal **Subscriptions > selected subscription > Resource groups**; confirm the approved existing group and tenant | Subscription/billing owner provides approved access/resource registration and spending approval; no subscription is required from the reader personally if approved environment funding already exists |
| Studio environment funded | Owner opens PPAC **Manage > Environments > selected environment** and verifies its name/ID/region; compare to the Studio switcher | Billing/environment administrator verifies credit allocation or the billing plan's actual environment association, not just a tenant plan count |

Keep workspace/capacity/environment identifiers in approved private records,
not the repository. The Fabric workspace and Power Platform environment are
**different containers**, linked here by authenticated tools rather than a
shared name/ID.

**Readiness check:** before agent setup you can identify the approved capacity/
workspace with the owner, select the approved Studio environment, confirm
maker/edit access and verify authorized funding. If you have no backend, use
the [Fabric deployment module](../../lab-guide/01-deploy-fabric.md) in a new empty workspace, then
confirm the model/ontology and create the specialists as described in the
Fabric guide. Do not run deployment against an existing workspace.

## Fabric capacity, tenant and source access

- Microsoft's tool-based guide lists **paid F2 or higher**, or **P1 or higher
  with Fabric enabled**, plus the required AI cross-geo processing/storage
  tenant settings. These are service prerequisites, not a workload-sizing
  guarantee. Have the administrator review the linked tenant requirements;
  do not enable settings without approval.
- **F8** is a modest-scale deployment example, not a performance guarantee.
  F64 is not a universal lab requirement; do not assume trial capacity meets
  the paid-capacity requirement.
- Both Fabric agents must be published and answer their intended questions in
  Fabric. Use the same tenant and account in Fabric and Studio for setup.
- Obtain appropriate read access to each agent and its underlying source.
  Editing agents/model Prep for AI requires the corresponding edit rights;
  don't grant broad admin roles to resolve ordinary read-access problems.
- Fabric results can leave the Fabric compliance/geographic boundary when
  processed in Studio. Review cross-service data handling even for a demo.
- Fabric workload access and Power BI licensing differ: a Free Fabric license
  can work with non-Power BI items on appropriate capacity, but does not supply
  capacity. Authors of shared Power BI items need Pro/PPU (or applicable
  individual trial). Below F64, viewers also need Pro/PPU or an applicable trial;
  F64+ permits Free viewers with the required viewer access. PPU alone is not
  Fabric capacity. Confirm your scenario rather than assuming an employee
  license includes every role.

## Studio maker and environment readiness

- Select the intended [Copilot Studio](https://copilotstudio.microsoft.com)
  environment and confirm permission to create/edit agents there.
- The tool-based Fabric guide lists a **Microsoft 365 Copilot license** and a
  user license for each builder/manager. Confirm current entitlements and
  environment eligibility with your licensing administrator.
- Confirm approved credit allocation or PAYGO funding for **that environment
  before creating/testing**. Microsoft documents that the newer Microsoft
  Copilot harness consumes credits during building, Preview, testing and
  evaluations, unlike the standard harness's after-publish billing scope.
  Do not apply a standard-harness or end-user licensing exemption to every
  builder/test interaction. A Copilot license alone is not proof of funding.

## Funding readiness and reported PAYGO resolution

The user reported that connected Fabric tools could not be tested until an
authorized administrator enabled PAYGO. This is a reported working path, not a
requirement to create another plan if approved funding already exists:

The user's steps were:

1. Open **Power Platform Admin Center**.
2. Go to **Licensing > Billing Plans**.
3. Click **New Billing Plan**.
4. Enter **Name: CopilotStudioPAYGO**, select the authorized **Azure
   Subscription**, select an existing **Resource Group**, and choose
   **Meter: Copilot Studio**.
5. Create the billing plan.
6. Verify the new billing plan shows **Enabled** under **Licensing > Billing
   Plans**.
7. Go to **Licensing > Copilot Studio** and confirm **Billing Plans = 1**.
8. Wait a few minutes for propagation.
9. Open the Copilot Studio agent and start a **New Chat**.

**Required association check:** ensure the plan is linked to the **actual
environment containing the agent**. In the current documented flow, **Next >
Select environments** lets the authorized admin select its region and
environment, then **Save**. Compare the environment details to Studio's
environment switcher. **Billing Plans = 1 alone is not proof of this link.**
Current portal labels may instead show **Pay-as-you-go plans > New billing
plan**, an **Azure subscription** choice and the **Power Platform products**
selector (including **Dataverse + Copilot Studio** in some views).

**Expected result:** the correct environment has approved funding before build/
test consumption. An existing credit allocation may already meet this need.
PAYGO setup requires an eligible environment administrator/billing authority
and authorized Azure subscription/resource-group access; Microsoft's setup
guide lists production/sandbox environments. Ask the appropriate owners rather
than requesting blanket role grants. Creating a plan creates a Power Platform
account resource and enables Azure billing; it is not a repository operation.
Do not hard-code IDs or promise ACR/MACC eligibility, a specific charge or free
usage. Monitor environment consumption in **Licensing > Copilot Studio**.

## Teams and Microsoft 365 consumer readiness

Before sharing, confirm intended-user entitlements, tenant app policies,
approval/availability and the channel's published version. These are separate
from maker funding. With **User** authentication each consumer needs access to
the Fabric agents/sources; with **Maker** authentication consumers see data
through the maker's access. Have the owner approve the identity/audience;
never switch modes to bypass a user's denied access. Publication does not
grant app approval, licensing or source permissions.

## Microsoft 365 and Cowork licensing

- Confirm an eligible Microsoft 365 base subscription and assign the applicable
  Copilot entitlement. E3/E5, Power BI Pro/PPU, and Studio credits alone do not
  establish that entitlement.
- For the documented Cowork work-account route, assign **Microsoft 365 Copilot**
  and enable Cowork with approved usage billing. In worldwide tenants, confirm
  a spending policy covers the user and includes Cowork. Government tenants
  have different availability and enablement rules.
- Permit the selected custom role ZIP and start with **Only you** sharing.
  Confirm authorized Fabric, Excel, PowerPoint, and Outlook access for the
  intended workflow; uploading a plugin does not grant these services.
- Microsoft also documents PAYGO for agents in Copilot Chat. Treat that as a
  separate deployment/licensing route, not a replacement for this guide's
  Studio builder or licensed Cowork requirements.

### Official licensing and billing references

- [Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses)
  and [Fabric-to-Studio prerequisites](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-copilot-studio-tool).
- [Copilot license options](https://learn.microsoft.com/copilot/plan/copilot-license-options)
  and [license assignment](https://learn.microsoft.com/microsoft-365/admin/manage/assign-licenses-to-users).
- [Studio usage billing](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/billing-credit-overview)
  and [Copilot Chat PAYGO](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-set-up#create-billing-plan-for-microsoft-365-copilot-chat).
- [Cowork prerequisites](https://learn.microsoft.com/copilot/cowork/get-started#prerequisites)
  and [administration](https://learn.microsoft.com/copilot/cowork/cowork-admin-governance).

This reference preserves supplied procedures and observed UI paths from
**November 17, 2026**. Integration, Fabric licensing, and newer-harness billing
documentation were rechecked December 3, 2026; the PAYGO sequence remains a
reported procedure, not a new live test. The manual two-specialist design is
not a service-exported solution; compare current settings before applying
authorized changes. The separate
[packaged agents](../../solutions/FabricMCSDemos/README.md) have their own import and
validation steps.
