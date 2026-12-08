# Module 0: Check readiness

- **Outcome:** ready-to-use Fabric, Studio and Cowork environments.
- **Who:** both builders, with your workspace and environment owners.
- **Before:** read [Getting started](../GETTING_STARTED.md).

<a id="studio-package-and-cowork-readiness"></a>
<a id="1-confirm-the-three-services"></a>

## 1. Confirm access

- **Fabric:** sign in to [Fabric](https://app.fabric.microsoft.com). Use a
  dedicated **empty workspace** on approved capacity, with Admin/Member access
  for deployment. Ask your administrator to enable data agents and ontology.
- **Copilot Studio:** sign in to [Studio](https://copilotstudio.microsoft.com)
  with the same account and tenant. Select the environment where you can
  create agents and use **Fabric IQ Data MCP**.
- **Cowork:** confirm access to Cowork, custom plugins, Fabric IQ and PowerPoint.
  You will connect these in Module 7.
- **Runtime:** choose a Fabric runtime with Python **3.10-3.12**, matching the
  launcher package, and allow its GitHub/PyPI downloads.
- **Ontology version:** this lab's launcher uses the old ontology experience,
  which retires **January 31, 2027**. Before deployment, review the
  [version guidance](04-ontology-and-relationships.md#3-handle-version-or-binding-gaps-safely)
  with your workspace owner.

**Microsoft Learn prerequisites:**

- [Fabric data agents in Studio: capacity, licenses, tenant settings and permissions](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-copilot-studio-tool#prerequisites).
- [Cowork with Fabric IQ: prerequisites](https://learn.microsoft.com/fabric/iq/connectors/cowork-overview#prerequisites).
- [Studio usage-based billing](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/billing-credit-overview).

**You should see:** an empty Fabric workspace, the intended Studio environment,
and Cowork available for your account.

**If not:** ask the relevant service owner to resolve access using these
references. For provisioning or funding help, use the
[administrator setup guide](../docs/reference/ENVIRONMENT_READINESS.md).

<a id="2-agree-costs-and-cleanup"></a>

## 2. Agree ownership and spending

- Confirm your organization approves the capacity and usage charges for this lab.
- Name the resource owner and agree when to stop or remove the demo.
- Read [Module 8: cleanup](08-reconcile-and-cleanup.md) before deploying.

**You should see:** an owner-approved workspace and spending boundary.
**If not:** get approval before starting billable work.

<a id="3-check-microsoft-365-and-cowork-readiness"></a>
<a id="optional-readiness"></a>
<a id="3-keep-identity-and-data-boundaries-clear"></a>

## 3. Use the demo safely

- Use **synthetic data only**; do not upload production patient data.
- Leave **`GITHUB_TOKEN` empty**. Public downloads need no GitHub token.
- Use approved connections and source permissions; do not bypass denied access.
- Keep credentials, tenant/workspace IDs and billing details out of screenshots.

**You should see:** the approved accounts and connections ready for the lab.
**If not:** resolve access with the owner before continuing.

[Back: Getting started](../GETTING_STARTED.md) | **[Continue: Module 1 - deploy Fabric](01-deploy-fabric.md)**
