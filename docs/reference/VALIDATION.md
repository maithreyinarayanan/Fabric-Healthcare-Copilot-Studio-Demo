# Walkthrough review checklist

Use this page to rehearse the demo or review a customer walkthrough.
For setup instructions, start with [Getting started](../../GETTING_STARTED.md);
the module checkpoints tell you what to check as you build.

## Evidence available

- **Repository checks:** automated deployment guards, notebook structure,
  navigation, local links and synchronized architecture assets.
- **Your walkthrough:** Fabric run history, source queries, Studio tool calls,
  the reviewed briefing and the actual six-slide Cowork deck.

Record the results of your own environment checks alongside the source revision.
Repository checks and example screenshots serve a different purpose from a
completed run in your tenant.

## Operator-run acceptance

Follow the required modules in an approved disposable workspace. Module 2
and the expandable source tours are optional learning material. Check each group:

### Fabric foundation

- [ ] Download the launcher from main; leave the preset public source and deployment options unchanged.
- [ ] Enter the approved target workspace ID and confirm it before running; no GitHub token is needed.
- [ ] Confirm the generator, master pipeline and required child activities succeed.
- [ ] Inspect populated Gold tables, keys and fact grain.
- [ ] Check model binding, refresh and governed measure results.
- [ ] Save and reopen the model's AI schema and instructions.
- [ ] Inspect ontology bindings and a supported Patient/Encounter/Provider path.

### Data agents and Healthcare agent

- [ ] Create your own Analytics agent with the model only and Relationship agent with the ontology only; save instructions, test and publish both.
- [ ] Leave the inherited HLS/Ontology agents unchanged.
- [ ] Test supported questions, bounded examples and unsupported/denied requests.
- [ ] Connect both data agents to **one Healthcare Intelligence Agent** in Studio.
- [ ] Test Analytics, Relationship and sequential mixed routing.
- [ ] Follow the Revenue Cycle scenario and reconcile the in-chat briefing with
  actual tool evidence: payer, period, filters, units, denominators and examples.

### Cowork and close

- [ ] Enable Revenue Cycle Leader and connect its own Fabric IQ/PowerPoint tools.
- [ ] Open the generated deck and confirm **six slides**.
- [ ] Review its payer, period, trends, examples and meeting questions.
- [ ] Explain any scope differences from the Studio briefing.
- [ ] Complete the [cleanup or retention checklist](../../lab-guide/08-reconcile-and-cleanup.md).

For optional packaged Studio examples, email, channels, Power BI or RTI,
record a separate result. Additional walkthroughs are available in
[Studio examples](../../solutions/FabricMCSDemos/README.md) and
[Cowork](../../cowork/README.md).

## Private run record

Keep the following in your organization's approved private location:

- Source commit, runtime/dependency versions and configuration.
- Capacity/region, seed/reference date and actual job/activity results.
- Table, model and ontology checks; agent/tool traces; reviewed output links.
- Resource owners, observed usage and cleanup/retention decisions.

Use synthetic records. Redact credentials, tenant/account/workspace IDs and
billing details before sharing screenshots or support information.

## Release gates

Before sharing an updated repository walkthrough, the owner reviews:

- Content accuracy, links, screenshots and module handoffs.
- The recorded setup, output review and recovery checks for the published revision.
- Attribution and redistribution/license terms for adapted content, packages,
  screenshots and dependencies. Attribution alone is not a license grant.
- Synthetic-data boundaries: this lab does not provide clinical advice or
  approval to use production patient data.
