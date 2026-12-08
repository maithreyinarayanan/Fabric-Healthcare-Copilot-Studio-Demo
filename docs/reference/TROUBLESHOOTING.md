# Troubleshooting: find the failing layer first

Stop at the **first failed operation**. A later empty report or agent error
may be a consequence, not the cause. Do not rerun deployment blindly, disable
guards, paste tokens or switch identities to bypass a denied operation.

## 1. Public GitHub source access

Expected source: `maithreyinarayanan/Fabric-Healthcare-Copilot-Studio-Demo`.
The original owner's source is not required. Keep `GITHUB_TOKEN` empty.

The audit found that the launcher/YAML/guide previously named
`mnarayanan_microsoft`. Its anonymous API ZIP and raw helper requests returned
404; this public copy's archive and baseline assets were accessible. The
original private route also fetched the ontology helper and its parts without
GitHub authentication even if the archive downloader had a token.
That is a verified configuration problem, **not proof of the peer's exact
historical error**; the actual failure log has not been supplied.

| Symptom | Check | Safe response |
|---|---|---|
| 404 on `api.github.com` or `raw.githubusercontent.com` | Owner, repository, published ref and case-sensitive path; private sources can also return 404 | Use the reviewed public copy/ref; do not request original private access |
| 403/429 | Response's rate-limit/retry headers and proxy policy; 403 is not always authentication | Respect retry advice; ask the network administrator about runtime egress |
| HTTP 200 but JSON/ZIP/code parse error | Content type and whether a proxy/login page returned HTML | Reject non-assets; HTTP success is not content verification |
| DNS/TLS/timeout | Can the actual Fabric runtime reach GitHub API, raw and archive redirect hosts? | Use approved network support; do not disable certificate checks |
| Helper missing on main | Was a candidate notebook downloaded from a different branch than configured? | Use the same reviewed **published** branch/commit; local edits are not downloadable |
| Package failure | Python range, pip output, package/runtime dependencies and PyPI egress | Use supported runtime; do not force `--ignore-requires-python` |

The launcher resolves the chosen ref once and uses the resulting commit for
downloads. A successful browser download or GitHub CLI session does not prove
anonymous access **from Fabric**. Do not put an Entra/Fabric bearer token in a
GitHub field; it cannot grant GitHub repository access.

## 2. Fabric identity, permissions and workload readiness

| Symptom | Check |
|---|---|
| Notebook credential/token call fails | Intended Microsoft account/tenant, notebook execution context and organization's sign-in/conditional-access requirements |
| Inventory 401/403 or missing context | Workspace role/read access and current workspace/notebook IDs; preflight must fail closed |
| Fabric API 401 after earlier success | Session/token freshness and actual token audience for the failing API; use supported credential acquisition, never copy/paste or print tokens |
| Fabric API 403 | Item/workspace/source permissions, tenant feature settings, capacity/region and policy; a valid token does not establish authorization |
| Fabric API 404 | Intended workspace/item and authorized caller; not necessarily a GitHub access failure |
| Pipeline failure | Actual triggered job, first failed child activity, source/default lakehouse and full/incremental parameters |
| Model missing/refresh fails | Cell 8 creation/refresh status and target Gold/OneLake bindings; do not delete a model containing saved AI preparation |
| Ontology create/read/refresh/query fails | Exact Fabric endpoint/error, supported generation/definition format, AI/ontology enablement, source bindings, graph job readiness and permissions |
| Ontology appears but traversal is empty | Actual entity/edge definitions, data coverage and known synthetic ID; visibility is not query success |
| `NoSuchElementException` / result-parse error | Actual child notebook run status and query/data evidence | 

A result-parsing exception is **not automatically success**. The launcher stops
and requires investigation. If the underlying run did succeed, an authorized
operator must document it and agree scoped recovery; do not ignore the exception
or run every downstream stage manually.

The ontology implementation targets the inherited definition-backed
generation-1/child-graph route. Its compatibility must be established in the
customer tenant. If a newer experience is offered or a required path fails,
stop. Do not migrate, replace, manufacture joins, omit nodes or show a different
Analytics-only agent as proof that Relationship works.

## 3. Studio, policies and consumer access

| Symptom | Check |
|---|---|
| Tool/agent missing | Published Fabric version, same tenant/account, intended agent/source access, correct **Fabric IQ Data MCP** card |
| Funding/credits prompt | Actual Studio environment, allocated credits or applicable billing/spending policy, scope and propagation |
| Connector/action blocked | Both applicable advanced connector policies and DLP, plus skill/file/action controls; one allow does not override another block |
| Maker works, user fails | Approved authentication identity, user's source rights and entitlement; never switch to maker access as a workaround |
| Wrong tool or mixed response | Both saved tools/descriptions/instructions; Analytics first for aggregates, then exact entity/period/status passed to Relationship; inspect traces |
| Correct source, wrong metric | Model Prep for AI, measure definition, grain, date relationship and filters, not a GitHub token |
| Preview works, published channel fails | Optional channel's published version, consumer license, app approval/availability and source access |
| Cowork fails but Studio works | Separate Cowork enablement, spending policy, Fabric IQ/Office connection and plugin permission |

If only one tool succeeds, present its result as **partial**, with the missing
part named. Unsupported data is unavailable, not zero. Do not invent rates,
connections, clinical causes or treatment recommendations.

## 4. Collect a safe support record

Include the first failed cell/activity, reviewed source commit, runtime and
package versions, enabled flags, operation type, destination **service host**
and sanitized path, HTTP status, service error code, and redacted relevant
output. Keep job/item IDs in approved private records; use a sanitized
correlation ID only when your support policy permits it.

Never attach credentials, Authorization headers, decoded JWT payloads, account/
tenant/billing details, private workspace IDs, production records or a full
unredacted notebook. Screenshots of samples are not logs.

Use your tenant/workspace/environment administrators for permissions or billing,
and the repository issue template for a sanitized reproducible source defect.
There is no promised author-operated support or automatic recovery service.
[Cleanup and partial-deployment recovery](../../lab-guide/08-reconcile-and-cleanup.md)
explain the safe boundary.
