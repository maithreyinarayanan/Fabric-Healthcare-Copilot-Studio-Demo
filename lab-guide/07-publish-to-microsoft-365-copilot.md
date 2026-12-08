# Module 7: Publish to Microsoft 365 Copilot

**Optional extension. Goal:** use the approved Studio agent as an intended consumer, not only in
maker Preview. Complete the three routing checks in [Module 6](06-connect-copilot-studio.md).
Confirm [consumer licensing, app policies, and access](00-prerequisites.md#3-check-microsoft-365-and-cowork-readiness).

**Integration comes first:** both Fabric specialists are published, the
orchestrator's three Studio routes have passed. The required Revenue Cycle
packaged agent has its own configuration and tests. This module changes **availability to users**,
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
and the [Studio troubleshooting reference](../docs/reference/COPILOT_STUDIO_SETUP_GUIDE.md#troubleshooting).

[Previous: Studio](06-connect-copilot-studio.md) | [Next required: Cowork](08-cowork-and-outcomes.md) | [Cleanup](09-cleanup.md)
