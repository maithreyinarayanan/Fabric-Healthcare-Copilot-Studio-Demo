# Finish: clean up or deliberately retain the demo

**Required review, even if you keep the workspace.** Removing a Fabric workspace
does not cancel licenses, Studio billing, channels, plugins or every storage
charge. Cleanup must be authorized and scoped to **resources you own**.

> [!WARNING]
> Never delete a shared capacity, resource group, Power Platform environment or
> connection just to remove this demo. Do not pause capacity used by others.
> This checklist is awaiting live operator validation, not a tested teardown script.

## 1. Inventory before changing anything

In your approved private run log, record the tenant, workspace/capacity,
source revision, created item IDs, Studio agent/environment and any selected
extensions. Identify the owner of each and mark **demo-only**, **shared** or
**unknown**. Resolve unknown ownership before removal.

Include generated files, downloaded reports, embedded CSV/evidence JSON,
Office documents, required Revenue Cycle plugins/solutions, and any optional
test emails or channel publications.
Keep only synthetic records and approved redacted validation evidence.

For the required path, expect four lakehouses and their associated items,
notebook/pipeline definitions, the model, ontology/graphs, inherited agents,
your two manually created specialists, the Studio orchestrator, all agents
imported with the required solution, and the Cowork plugin/connections and
generated artifacts. Actual inventory is authoritative; do not delete by a
name prefix or a historic list.

## 2. Stop active work and narrow access

1. Inspect Fabric run history and stop/cancel active demo pipeline, notebook and
   Spark work using the appropriate authorized controls. Disable demo schedules.
2. If you enabled RTI, stop the simulator/streaming jobs and associated event
   ingestion, alerts and scheduled operations. Verify they are stopped; closing
   a browser tab does not prove a job ended.
3. Remove demo sharing and, if enabled, unpublish/disable approved Studio
   channels and app availability. Check intended consumers can no longer invoke
   the removed route.
4. Remove demo-only saved files and approved test messages/attachments according
   to your retention policy. Email cannot be assumed retractable.

## 3. Remove only the chosen demo resources

| Route used | Authorized cleanup and verification |
|---|---|
| Fabric foundation | After evidence review, use workspace settings' actual delete/remove control for the **dedicated disposable workspace**, or ask its owner. Confirm the target name/ID and impact. If retaining a shared workspace, agree an item-by-item plan with its owner; this launcher is not an uninstall tool |
| Required Studio orchestrator | Delete the demo-only agent through the approved environment workflow; inspect remaining channels/connections. Do not delete the whole environment |
| Packaged Studio solution | Review managed/unmanaged removal behavior and dependencies. Unmanaged solution removal may leave components; managed uninstall may remove or be blocked by dependencies. Inventory and verify, do not assume uninstall removed everything |
| Outlook/other connections | Remove only demo-created unused connections after checking other apps/agents; do not revoke a shared connection blindly |
| Cowork | Remove/disable the demo role plugins and their sharing; remove demo-only generated Office artifacts/connections as approved |
| RTI/report extensions | Verify their items, jobs, connections and retained storage are included in the removal/retention decision |

Review service retention, recovery/soft-delete and storage behavior before
expecting data removal or zero billing. Do not advertise secure erasure from
an item disappearing in the UI.

## 4. Review billing separately

- Billing administrators review Studio credits, PAYGO association and any
  spending policy covering the demo environment. Detach or change a
  **demo-only** association only after checking other users/agents.
- The capacity owner decides whether to retain, pause or delete a **dedicated**
  eligible capacity. Pausing can settle cumulative/smoothed work charges;
  [Microsoft's pause/resume guidance](https://learn.microsoft.com/fabric/enterprise/pause-resume)
  explains the behavior. Storage and separate service bills can remain.
- Assigned subscriptions, reservations and contracts are separate decisions;
  deleting workspace content does not cancel them.
- Recheck Fabric Capacity Metrics, Azure billing and Studio usage after
  cleanup. Allow for reporting latency; absence of an immediate charge is not
  proof of no residual usage.

## 5. Sign off

Record which resources were removed, deliberately retained or blocked, who
approved, whether jobs/sharing stopped, and what storage/subscription/funding
exposure remains. Keep private identifiers out of the public repository.
Cleanup is complete only when this inventory is reconciled, not when a final
notebook message says it finished.

## Recovering a partial deployment

Do not rerun **Run all**, enable non-empty deployment, delete/recreate the model
or migrate the ontology to force progress. Preserve the first failure and actual
completed-job evidence; follow [troubleshooting](../docs/reference/TROUBLESHOOTING.md).

For this candidate there is **no validated automatic resume procedure**.
Your workspace owner may approve retaining the failed workspace for diagnosis
and starting a separately approved fresh disposable target, or scoped manual
recovery after reviewing dependencies and changes. Neither requires bypassing
guards or deleting unrelated resources. Reverify affected stages after recovery.

[Back to required Cowork endpoint](08-cowork-and-outcomes.md) | [Overview](../README.md)
