# Optional: publish to Microsoft 365 Copilot

**Optional extension. Goal:** use the approved Studio agent as an intended consumer, not only in
maker Preview. Complete the three routing checks in
[Module 6](../../lab-guide/06-connect-copilot-studio.md).
Confirm [consumer licensing, app policies, and access](../../lab-guide/00-prerequisites.md#3-check-microsoft-365-and-cowork-readiness).

This is outside the required Modules 0-8. Choose the intended route:

- **Studio tool-based agent:** follow the channel steps below. This shares the
  tested Healthcare Intelligence orchestrator, not a built-in Fabric agent.
- **Direct Fabric agent:** separately validate that agent in Fabric, then use
  **Publish > Publish to Agent Store** per
  [Microsoft's direct publishing guide](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-365-copilot).
  Setup uses the same tenant/account; recipients need access to the agent
  **and its underlying sources**.
- **Cowork:** a separate plugin and authorized Fabric IQ/PowerPoint connection;
  neither publication route configures it.

**Integration comes first:** both Fabric data agents are published, the
Healthcare agent's three Studio routes have passed. Revenue Cycle is the
scenario exercised in that Healthcare agent, not another required packaged
agent. This guide changes **availability to users**,
not model readiness or tool routing.

## 1. Enable the approved channel

For the documented tool-based Studio experience:

1. Open **Healthcare Intelligence Agent** and select **Publish**.
2. In **Agent published**, select **Teams + Microsoft 365**.
3. Enable the channel checkbox.
4. Under **Turn on Microsoft 365**, select **Make agent available in Microsoft
   365 Copilot**.
5. Select **Save and publish**.

If your tenant exposes different controls or requires approval, use the actual
approved publishing workflow with its administrator. Do not broaden sharing to
work around an unavailable app.

## 2. Open the published agent

From the channel's **Agent preview** card, select **See agent in Microsoft 365**.
Use **See agent in Teams** too if Teams is part of your approved demo.

This is the custom **Healthcare Intelligence Agent**, not Microsoft 365's
built-in Fabric IQ experience. Cowork is not configured by these publishing steps.

## 3. Test with the intended user

1. Verify the consumer can find/install the approved agent.
2. Ask `Compare collection rate by payer.` Confirm the correct tool, financial
   measure, period, and supporting amounts.
3. Repeat the relationship and mixed prompts from Module 6 using the verified
   synthetic ID.
4. Compare tool behavior with the tested Studio version.

With **User** authentication, the consumer needs access to both Fabric agents
and their underlying sources. With **Maker**, results use maker access; the
owner must explicitly approve that data audience.

If exposing one of the separate curated leadership agents, use its own approved
publishing steps and audience; publishing the orchestrator does not automatically
publish every imported agent.

## Checkpoint

An intended consumer can use the approved published version and its Fabric
tools. Publication alone does not prove app availability, entitlement, source
permissions, or successful execution.

If Preview works but the channel fails, inspect the published version, channel
settings, app policy/approval, and consumer access. Do not change data-agent
instructions to fix an installation or licensing problem.

See [Microsoft's tool-based publishing instructions](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-copilot-studio-tool#step-10-publish-your-agent)
and the [Studio troubleshooting reference](../reference/COPILOT_STUDIO_SETUP_GUIDE.md#troubleshooting).

[Back: Studio](../../lab-guide/06-connect-copilot-studio.md) | [Required path: Cowork](../../lab-guide/07-cowork-and-outcomes.md) | [Cleanup](../../lab-guide/08-reconcile-and-cleanup.md)
