# Module 0: Check prerequisites

**Goal:** confirm that the right people, services, and funding are ready before
you deploy or test. An organizational sign-in alone does not provide all of these.

Use approved existing resources where possible. Do not purchase services, create
billing plans, or change tenant settings without the responsible owner's approval.

## What must be ready, and when?

| Before you... | Have these confirmed |
|---|---|
| **Run the Fabric launcher** | Intended work account, **active approved capacity**, **Admin/Member** workspace access, and an **empty workspace** |
| **Prepare the model and inspect the ontology** | **Model-owner edit access** for Prep for AI, source/ontology access, and an owner-approved understanding of measures, dates, and relationship limits |
| **Build or test in Studio** | Published Fabric specialists and source access, required **builder licenses**, an approved **Power Platform environment**, and **funding for that environment** |
| **Use Microsoft 365 Copilot and Cowork** | Assigned **Copilot entitlement**, approved app/channel access, and **separate Cowork enablement, billing, and tool access** |

**For the full demo, check all gates with your administrators upfront.**
You can complete Fabric setup before the later services are ready, but do not
start an unfunded Studio test or treat a missing license as a notebook problem.
The detailed checks below explain what to request and who owns it.

## 1. Confirm accounts and Fabric access

| Requirement | Who needs it / why | How to check | Owner if missing |
|---|---|---|---|
| **Organizational account in the intended tenant** | Makers and consumers; consistent identity across services | Sign in to [Fabric](https://app.fabric.microsoft.com) and [Studio](https://copilotstudio.microsoft.com); confirm the **same tenant/account** | Identity administrator |
| **Fabric enabled and supported AI settings** | Fabric users; permits items and data-agent AI processing | Admin checks Fabric enablement and the required cross-geo AI processing/storage settings | Fabric tenant administrator |
| **Active supported paid capacity** | Workspace users; compute for the foundation and agent integration | Owner checks **Workspace settings > Workspace type**, capacity SKU, region, and **active state** | Capacity owner |
| **Approved empty workspace for deployment** | Foundation deployer only; avoids overwriting existing assets | Confirm it contains **no working items** and you can import/run notebooks and deploy artifacts | Workspace owner; upstream deployment expects **Admin/Member** access |
| Agent and underlying source access | Each agent user; grants authorized data access | Open the intended agents and sources; request least-privilege read access | Workspace/item owners |
| Model/agent edit access | Configuring specialists and Prep for AI | Model owner can edit `HealthcareDemoHLS`; agent maker can save/publish | Model and agent owners |

The [Fabric-to-Studio tool requirements](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-copilot-studio-tool)
list **paid F2 or higher**, or **P1 or higher with Fabric enabled**. This is an
integration eligibility minimum, **not a sizing recommendation** for simultaneous
Spark, reporting, and agent workloads. Do not assume a Fabric trial meets this
paid-capacity requirement.

The upstream Quick Start uses **F8 at modest scale** as its deployment example.
Retain headroom for Spark, Power BI, and any streaming you enable; neither that
example nor the integration minimum is a capacity/performance guarantee.

## 2. Confirm licensing and funding separately

| Requirement | Who needs it / why | How to check | Owner if missing |
|---|---|---|---|
| **Power BI author license** | Report/model authors; creation and sharing | Confirm **Pro/PPU** or an applicable individual trial | License administrator |
| **Power BI viewer license** | Report consumers | Below **F64**, viewers need Pro/PPU or an applicable individual trial; **F64+** permits Free users with viewer access | License administrator and report owner |
| **Microsoft 365 prerequisite subscription and Copilot entitlement** | People using the licensed Copilot experiences in this guide | Administrator confirms an eligible base subscription and **assigns** the applicable Copilot entitlement; an organizational sign-in or ordinary Microsoft 365 subscription alone is not proof | Microsoft 365 license administrator |
| **Studio builder/manager entitlements** | Agent makers; access to the demonstrated tool-based experience | Microsoft's integration guide lists a Microsoft 365 Copilot license and a user license for each builder/manager; confirm those and maker rights **separately from funding** | License administrator |
| **Approved Studio environment and maker/edit rights** | Studio makers; creates/edits the intended agent | Select the **correct environment** in Studio; confirm access before creating anything | Power Platform environment administrator |
| **Copilot Credits or approved PAYGO funding for that environment** | Makers/testers; pays for the chosen agent experience | Administrator verifies allocation or actual billing-plan **environment association** in PPAC | Billing/environment administrator |
| **Azure subscription and resource-group access, when needed** | Owner provisioning Fabric F capacity or Studio PAYGO; **not every learner personally** | Reuse approved capacity/funding; if missing, owner arranges subscription, permissions, and cost approval | Azure subscription/billing owner |

A Free Fabric user license does not supply capacity. **PPU does not provision
Fabric capacity either.** See [Fabric licensing](https://learn.microsoft.com/fabric/enterprise/licenses).

**Report authoring is optional; model readiness is not.** A learner need not
rebuild dashboards, but the model owner still needs the applicable license and
edit permissions to configure AI schema/instructions in the service. Viewing a
report is not proof of those rights.

> [!IMPORTANT]
> **Capacity, a user license, and usage funding are different requirements.**
> F64 is **not** a universal requirement for running this lab. An existing
> approved capacity or billing plan may be supplied by your organization;
> you do not need to create a personal Azure subscription just to participate.

For the newer Microsoft Copilot harness, **building, Preview, testing, and
evaluations can consume credits before publication**. Do not assume a Copilot
license proves funding or that another harness's billing exemption applies.
See [usage-based billing](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/billing-credit-overview).

### Copilot licensing at a glance

| Part of this demo | What must be ready |
|---|---|
| Build/manage the Studio agents | The integration's required builder/user licenses, approved environment, and maker/edit/import permissions |
| Run the published agent in Microsoft 365 Copilot | The intended user's applicable Copilot entitlement, published app availability, and source access under the approved authentication mode |
| Use Cowork | An assigned Microsoft 365 Copilot license for this documented work-account route, Cowork enablement, and separate approved usage-based billing/access policy |
| Generate Office artifacts or send a reviewed email | Appropriate Excel/PowerPoint/Outlook tool and account access; a role ZIP supplies neither those services nor their permissions |

Use Microsoft's current [Copilot license options](https://learn.microsoft.com/copilot/plan/copilot-license-options)
to check eligible subscriptions and included versus add-on entitlements, then
have the administrator [assign the required licenses](https://learn.microsoft.com/microsoft-365/admin/manage/assign-licenses-to-users).
Do not assume that Microsoft 365 E3/E5, Power BI Pro, or a Studio credit
allocation includes a Copilot entitlement.

Microsoft also documents a
[PAYGO route for agents in Microsoft 365 Copilot Chat](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-set-up#create-billing-plan-for-microsoft-365-copilot-chat).
That is a separate licensing/deployment scenario, not a substitute for the
documented Studio builder or Cowork requirements above. No fixed pricing,
free-use allowance, or Azure commitment eligibility is assumed here.

If the checks above reveal a gap, have the appropriate administrator use the
specific procedure needed: [create the missing Fabric/Studio setup](../docs/reference/ENVIRONMENT_READINESS.md#starting-with-no-fabric-or-studio-setup),
[confirm Studio environment readiness](../docs/reference/ENVIRONMENT_READINESS.md#studio-maker-and-environment-readiness),
or [associate and verify funding](../docs/reference/ENVIRONMENT_READINESS.md#funding-readiness-and-reported-paygo-resolution).
A tenant billing-plan count alone does not prove your environment is funded.

## 3. Check Microsoft 365 and Cowork readiness

| Experience | Check before continuing | Owner if missing |
|---|---|---|
| Teams / Microsoft 365 Copilot | Intended-user entitlement, agent availability/installation, tenant app policies, and channel approval | Microsoft 365/license administrator |
| Fabric tools in Studio | Owner-approved authentication for **each** tool: User uses consumer access; Maker exposes data through maker access | Agent and data owners |
| Cowork | Assigned Microsoft 365 Copilot license, Cowork available, and approved usage-based billing; for worldwide tenants, admin confirms the user is covered by a spending policy selecting Cowork | Microsoft 365 billing/Cowork administrator |
| Custom Cowork plugins | Tenant permits uploading/using the role ZIP; initial sharing limited to **Only you** | Plugin administrator |
| Cowork Fabric and Office tools | Authorized Fabric connection to Analytics/model; Excel and PowerPoint tools available for the selected output | Connection/data owners and Microsoft 365 administrator |

Publishing a Studio agent or uploading a plugin does not grant data access,
licenses, billing, or app approval. Do not switch to Maker authentication to
bypass a denied User connection.

Studio environment funding and Cowork access/billing are **separate checks**.
For worldwide Cowork, current administration uses spending policies, not the
older preview agent allow/block control. Government tenants have different
enablement and feature rules; use the relevant Microsoft guidance rather than
applying worldwide instructions unchanged.

See [Cowork administration](https://learn.microsoft.com/copilot/cowork/cowork-admin-governance)
and [Cowork getting-started prerequisites](https://learn.microsoft.com/copilot/cowork/get-started#prerequisites).
The original [role/plugin walkthrough](../cowork/README.md) includes the upload
screenshots and Fabric IQ connection guidance.
A visible Cowork entry alone does not establish permission or funding.

## 4. Prepare the browser and source

Use a supported browser with access to Fabric, Studio, Microsoft 365, and this
GitHub repository. The public-repository Fabric notebook route needs **no local
Python installation, clone, `.env`, or GitHub token**.
**Power BI Desktop is not required for the core path**; use the existing Direct
Lake model and the service for model preparation.

Confirm cost approval and the reviewed repository branch before deployment.
Keep real workspace/environment IDs, credentials, and private screenshots out
of Git; use approved private records.

Use synthetic data only. Review cross-service data handling: Fabric tool
responses processed by Studio can leave the Fabric compliance/geographic
boundary. Prompts and schema selections are not security controls.

## Checkpoint

You can identify the approved workspace/capacity and Studio environment,
confirm your role, and have the owners verify licensing, funding, and intended
consumer access. Cowork readiness must be complete before the Cowork stage.

If anything is missing, stop at that gate and use the owner column above.
Do not grant yourself broad admin access to make the walkthrough work.

Official integration, licensing, billing, and Cowork references reviewed
December 3, 2026; recheck current terms and tenant availability before use.

[Back to overview](../README.md) | [Next: deploy Fabric](01-deploy-fabric.md)
