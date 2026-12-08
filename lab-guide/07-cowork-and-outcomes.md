# Module 7: Cowork, Fabric IQ, and the payer-meeting deck

- **Outcome:** a reviewed **six-slide payer-meeting PowerPoint**.
- **Who:** Copilot/Cowork builder, with the evidence reviewer.
- **Before:** complete [Module 6](06-connect-copilot-studio.md). Note the payer and period from your reviewed briefing.

<a id="1-follow-the-original-cowork-and-fabric-iq-walkthrough"></a>

## 1. Set up Revenue Cycle Leader

Use the Cowork setup walkthrough to upload the Revenue Cycle Leader plugin
and connect the tools that will create your payer-meeting deck.

**Stay with Revenue Cycle.** The shared setup page illustrates other roles,
including Quality and Pharmacy. Use it for the upload controls only, select
**Revenue Cycle Leader**, then return here for the Revenue Cycle prompts.
The three-prompt workflow below continues the payer investigation from Module 6.

1. [Download Revenue Cycle Leader](../cowork/packages/Revenue_Cycle_Leader_Cowork.zip).
2. Follow [Get started: upload and enable the plugin](../cowork/README.md#get-started).
3. Confirm **Revenue Cycle Leader** is enabled and connect the authorized
   **Fabric IQ** and **PowerPoint** tools.

Cowork uses its own connections. Studio does not transfer conversation state,
data permissions or tools to Cowork. For service prerequisites, return to
[Module 0](00-prerequisites.md#1-confirm-access).

**You should see:** the enabled plugin, Fabric IQ and PowerPoint tools.
**If not:** follow the [original setup checks](../cowork/README.md#get-started);
changing Studio channels will not configure Cowork.

<a id="2-close-with-the-leadership-story"></a>

## 2. Run the three-prompt workflow

Open [Revenue Cycle Leader: Try it](../cowork/plugins/revenue-cycle-leader/README.md#try-it).
Use its three prompts as separate turns:

- **Ask:** how did claims and denials look for your payer and period?
- **Investigate:** what changed, and which denial reasons contribute most?
- **Create:** request a six-slide payer-meeting PowerPoint.

Replace the sample payer and quarter with the values you verified in Module 6.
Review the returned evidence between turns before asking for the deck.

**You should see:** answers grounded in Fabric and an actual PowerPoint file.
**If not:** inspect the failing Fabric IQ or PowerPoint call and retry that
step after resolving the error. A text outline is not the finished deck.

<a id="3-check-the-final-output"></a>

## 3. Review the deck

- Open the generated PowerPoint and confirm **six slides**.
- Check the payer, period, filters, measures and financial units.
- Compare the findings with the Healthcare agent's briefing. Explain any
  difference in scope rather than forcing identical numbers.
- Keep connected examples labeled as examples, separate from aggregate totals.
- Review the meeting questions and remove unsupported conclusions.

**You should see:** a reviewed briefing and six-slide deck for the same payer
meeting. Denied billed amounts are not realized losses or guaranteed recovery.
**If not:** correct the mismatched source, scope or tool result before sharing.

## Reference workflows

- [Quality Leader prompts](../cowork/plugins/quality-leader/README.md#try-it).
- [Pharmacy Leader prompts](../cowork/plugins/pharmacy-leader/README.md#try-it).
- [Optional Microsoft 365/Teams publication](../docs/optional/PUBLISH_TO_MICROSOFT_365.md).

These are separate exercises, not additional steps for the Revenue Cycle deck.

[Back: Healthcare agent and Revenue Cycle story](06-connect-copilot-studio.md) | **[Continue: Module 8 - reconcile and clean up](08-reconcile-and-cleanup.md)**
