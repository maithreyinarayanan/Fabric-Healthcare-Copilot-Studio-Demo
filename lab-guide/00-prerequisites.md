# Module 0: Check prerequisites

**Check this once with your administrators.** Reuse approved resources rather
than buying capacity or creating billing plans yourself. You can start the
Fabric part while later-stage access is being arranged.

## What you need

| When | Confirm | Ask if missing |
|---|---|---|
| **Start Fabric** | Work account in the intended tenant; Fabric/AI settings enabled; active paid capacity; **Admin/Member** access to a **new empty workspace** | Fabric/workspace owner |
| **Prepare the model and agents** | Edit access to `HealthcareDemoHLS` and the agents; read access to the intended sources and ontology | Model/data owner |
| **Build and test Studio** | The integration's **Microsoft 365 Copilot and builder/user licenses**; an approved Power Platform environment with maker/import rights and **Copilot Credits or approved PAYGO** associated with it | Licensing and environment administrator |
| **Use Microsoft 365 Copilot** | Assigned Copilot entitlement, approved published app/channel, and source access for the intended user | Microsoft 365 administrator |
| **Use Cowork** | Assigned **Microsoft 365 Copilot license**, Cowork enablement and approved usage billing, custom-plugin permission, and authorized Fabric/Office tools | Cowork/Microsoft 365 administrator |

**Capacity, user licenses, and usage funding are separate.** A work account,
E3/E5, Power BI Pro/PPU, or a Copilot license does not by itself supply all three.
Studio building and Preview can consume credits before publication.

## Capacity and Power BI in brief

- Fabric-to-Studio integration requires **paid F2+**, or **P1+ with Fabric
  enabled**. This is eligibility, not a workload-sizing recommendation.
- **F8** is a modest-scale deployment example, not a performance guarantee.
  **F64 is not required for the lab.** Do not assume a Fabric trial qualifies.
- The model owner needs an applicable **Power BI author license and edit
  rights**. Below F64, report viewers need Pro/PPU or an applicable trial;
  F64+ permits Free viewers with the required access.

## Before starting

Use a supported browser and the intended account/tenant across services.
The core route needs **no local Python, clone, `.env`, GitHub token, or Power BI
Desktop**. Use **synthetic data only** and keep credentials and private IDs out
of Git. A personal Azure subscription is unnecessary when your organization
provides the approved resources.

<a id="3-check-microsoft-365-and-cowork-readiness"></a>

## Before the Copilot stages

Have the owner approve tool authentication and cross-service data handling.
**User** authentication uses each consumer's source access; **Maker** uses the
maker's access. Do not switch identities to bypass a denied connection.
Studio funding and Cowork enablement/billing are separate checks.

**Missing something?** Send the owner the specific
[environment setup](../docs/reference/ENVIRONMENT_READINESS.md#starting-with-no-fabric-or-studio-setup),
[Studio funding](../docs/reference/ENVIRONMENT_READINESS.md#funding-readiness-and-reported-paygo-resolution),
or [Microsoft 365/Cowork checklist](../docs/reference/ENVIRONMENT_READINESS.md#microsoft-365-and-cowork-licensing)
instead of troubleshooting a license in the notebook.
The administrator reference retains the detailed requirements and official links.

**Ready?** Identify your workspace/capacity and the owners for later-stage
access, then begin. Resolve each service's missing access or funding before
using that service.

[Back to overview](../README.md) | [Next: deploy Fabric](01-deploy-fabric.md)
