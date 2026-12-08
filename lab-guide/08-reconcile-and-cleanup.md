# Module 8: Reconcile and clean up

- **Outcome:** reviewed outputs and an agreed cleanup or retention decision.
- **Who:** both builders, the reviewer and resource owners.
- **Before:** complete [Module 7](07-cowork-and-outcomes.md); read this page before provisioning too.

<a id="1-reconcile-both-artifacts"></a>

## 1. Reconcile the briefing and deck

- Open the Healthcare Intelligence Agent's briefing and the actual **six-slide**
  Cowork deck.
- Compare the payer, period, population, filters, measure definitions and units
  with the returned source/tool evidence.
- Label bounded examples separately from aggregate results.
- Keep findings, hypotheses and missing evidence distinct.

**You should see:** a reviewer can trace each finding to its source.
**If not:** return to the relevant data-agent query or Cowork tool call,
correct the scope and regenerate the affected output.

<a id="2-inventory-before-changing-anything"></a>

## 2. Decide what to keep

With the resource owners, list the demo resources in an approved private record:

- Fabric workspace, capacity, lakehouses, notebooks, pipelines, model,
  ontology/graphs and data agents.
- Healthcare Intelligence Studio agent and its connections.
- Cowork plugin, connections, generated documents and downloaded copies.
- Any optional reports, packages, channels, test emails or streaming resources
  you added separately.

Mark each resource **remove**, **retain** or **shared**. Keep ownership and
identifiers private.

**You should see:** an owner-approved plan for every resource.
**If not:** leave shared or unknown resources untouched until ownership is clear.

<a id="3-stop-active-work-and-narrow-access"></a>
<a id="4-remove-only-the-chosen-demo-resources"></a>

## 3. Stop and remove demo-only resources

> [!WARNING]
> Remove only resources you own and are authorized to remove. Never delete a
> shared capacity, Power Platform environment or connection to clean up this lab.

1. Stop active demo pipeline, notebook and Spark jobs; disable demo schedules.
2. If used, stop RTI simulators, ingestion, alerts and streaming jobs.
3. Remove demo sharing and disable any optional channels you published.
4. Delete the dedicated disposable Fabric workspace, or agree item-by-item
   removal with its owner if the workspace is shared.
5. Remove the demo-only Studio agent and unused connections. Remove/disable
   the Cowork plugin and delete demo documents according to your retention policy.
6. If you imported optional Studio solutions, inspect their dependencies and
   remaining components after removal.

**You should see:** selected resources removed and demo jobs/sharing stopped.
**If not:** record the remaining resource and its owner; do not broaden deletion
or remove dependencies used by other applications.

<a id="5-review-billing-separately"></a>
<a id="6-sign-off"></a>

## 4. Close billing and ownership

- Ask the capacity owner to retain, pause or delete **dedicated** capacity as
  agreed. See [Microsoft Learn: pause and resume capacity](https://learn.microsoft.com/fabric/enterprise/pause-resume).
- Ask the billing owner to review demo-only Studio funding and ongoing usage.
  Use the [administrator cost checklist](../docs/reference/ENVIRONMENT_READINESS.md#cost-approval-and-runtime-checks).
- Confirm retained storage, subscriptions and documents have an owner.

Deleting a workspace does not cancel separate licenses, funding or storage
charges.

**You should see:** an agreed list of removed and retained resources with
remaining costs assigned. **If not:** keep the outstanding items in the owner's
cleanup record.

## Recovering a partial deployment

Do not blindly rerun **Run all**, disable the empty-workspace guard or
delete/recreate existing items to force progress. Keep the first error and
completed-run details, then use [troubleshooting](../docs/reference/TROUBLESHOOTING.md).
Agree scoped recovery or a new approved disposable workspace with its owner.

[Back: Cowork and deck](07-cowork-and-outcomes.md) | **[Finish: return to overview](../README.md)**
