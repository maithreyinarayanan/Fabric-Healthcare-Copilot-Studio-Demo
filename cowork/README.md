# Healthcare leaders in Cowork

Let Fabric do the data heavy lifting. Cowork takes the verified analysis,
helps you investigate what changed, and turns it into something the team can
use: a quality meeting deck, a pharmacy review workbook or a payer briefing.
These use the same leadership personas as the
[Copilot Studio solutions](../solutions/FabricMCSDemos/README.md), with fresh
editable Office artifacts rather than bundled report engines.

## Pick a role

| Icon | Source plugin | Question -> investigation -> useful artifact |
|---|---|---|
| ![Quality shield and outcomes pulse](plugins/quality-leader/color.png) | [Quality Leader](plugins/quality-leader/README.md) | Readmission trend -> concentration and bounded encounters -> five-slide quality meeting |
| ![Pharmacy capsule and coverage marks](plugins/pharmacy-leader/color.png) | [Pharmacy Leader](plugins/pharmacy-leader/README.md) | Chronic medication coverage -> observed insulin fill gaps -> pharmacy review workbook |
| ![Revenue claim and payment coin](plugins/revenue-cycle-leader/color.png) | [Revenue Cycle Leader](plugins/revenue-cycle-leader/README.md) | Payer claims/denials -> reasons and examples -> six-slide payer meeting |

Each independent plugin contains `.claude-plugin/plugin.json`, two
`skills/<name>/SKILL.md` files, a native M365 `manifest.json`, paste-ready prompts
and original icons. Ready-to-upload **native app-package ZIPs** are below.
The PNGs are 192x192 color and 32x32 white-on-transparent outline, with editable
SVG sources. This is original demo artwork, not Microsoft branding/endorsement.
No patient reports, connectors, scripts, document engines or marketplace are
bundled.

## Before trying the workflows

Use an approved Agent Skills host and a Microsoft 365 Copilot/Cowork-enabled
tenant for the M365 path. Configure authorized Fabric data access separately
to the published **HealthcareAnalyticsAgent / HealthcareDemoHLS**.
**Fabric IQ is already added in the user's setup shown below**; don't add a
duplicate connector. For another reader, if Fabric IQ is missing, add the
authorized Fabric IQ connection separately and confirm access to the intended
Fabric workspace/source. These skill-only ZIPs don't include Fabric IQ.
Apply and
test the [expanded Analytics selections and model instructions](../DATA_AGENT_GUIDE.md):
recorded diagnoses, named medications and observed fills are now in the
repository's target scope, not automatically enabled in the live service.

The host also needs native Excel/PowerPoint (and Word for requested alternatives)
capabilities. A plugin teaches a workflow; it does **not** grant source access,
tools or credentials. No Cowork-to-Studio route or MCP endpoint is configured
here. If data access is unavailable, explain which source is missing and offer
a **structure-only draft, no verified data**. Don't replace evidence with
sample numbers. With data but no document tools, return the grounded content
in chat and state that no editable file was created.

Use synthetic demo data in an approved environment. IDs in bounded reviews are
still sensitive; don't publish patient-level files or send messages by default.
Human reviewers retain clinical and operational decisions.

## Upload a role package

| Role | Native Microsoft 365 app-package ZIP |
|---|---|
| Quality Leader | [Quality_Leader_Cowork.zip](packages/Quality_Leader_Cowork.zip) |
| Pharmacy Leader | [Pharmacy_Leader_Cowork.zip](packages/Pharmacy_Leader_Cowork.zip) |
| Revenue Cycle Leader | [Revenue_Cycle_Leader_Cowork.zip](packages/Revenue_Cycle_Leader_Cowork.zip) |

Each archive has **five files**: `manifest.json`, `color.png`, `outline.png`
at the ZIP root and two `skills/<name>/SKILL.md` files. There is no outer role
directory, `.claude-plugin` folder, connector/auth configuration or patient
output in these ZIPs. The manifest uses Microsoft's **1.28** schema with two
`agentSkills` folder entries and a distinct stable app ID per role.

Open **Plugins** in the left navigation, select the **Cowork** tab, then
**Add > Upload**. Choose one role ZIP from the table above.

![Copilot Plugins page with Cowork selected and Add menu open to Upload](../docs/images/cowork/upload-menu.png)

After uploading, confirm the role appears under **Added**. The user's screenshot
shows **Revenue Cycle Leader**, **Quality Leader**, **Pharmacy Leader** and the
already-added **Fabric IQ** connection.

![User's Added plugins: Revenue Cycle Leader, Quality Leader, Pharmacy Leader and existing Fabric IQ](../docs/images/cowork/added-role-plugins-fabric-iq.png)

Open **Pharmacy Leader** to inspect `medication-coverage-review` and
`pharmacy-review-list`, and check its enabled control. The screenshot shows
both skills and the toggle in its enabled position.

![Pharmacy Leader details showing both packaged skills and the enabled toggle](../docs/images/cowork/pharmacy-plugin-skills.png)

Try the role's three prompts after checking source access. Keep initial sharing
to **Only you** if prompted; tenant controls can affect availability. These are
user-provided installation/display screenshots, not evidence of the selected
Fabric workspace/agent, expanded model scope, completed queries or Office
output. The crops omit sidebar conversations/projects and the unrelated plugin.

**Publisher metadata is user-supplied:** `Microsoft CSA`, with
`https://www.microsoft.com/en-us` in all three developer URL fields
(`websiteUrl`, `privacyUrl`, `termsOfUseUrl`). Those exact values were retained,
not replaced with inferred policies. An HTTPS homepage is **not verification
of applicable privacy/terms documents or publisher endorsement**. Tenant
acceptance and store-policy review can require more specific URLs; update the
role's manifest with approved values and rebuild before broader distribution.
These packages are not claimed to be production/store-ready.

### Source versus package

The role directories remain editable portable source. Their
`.claude-plugin/plugin.json` is for portable discovery; their `manifest.json`
is the native M365 package manifest. Upload the **named ZIPs above**, not an
archive of the whole source directory. Skill/source access and document tools
remain separate dependencies even after installation.

The installed `atk` failed at startup, so these packages were assembled using
Microsoft's documented hand-authored layout, then checked against the **actual
official v1.28 JSON schema**, skill frontmatter/path rules, icon dimensions/
transparency and ZIP root contents. Packaging needs no tenant provisioning.
To rebuild one role after reviewing its manifest, run from that role directory:

```powershell
Compress-Archive -Path manifest.json,color.png,outline.png,skills -DestinationPath .\Quality_Leader_Cowork.zip
```

Use the corresponding role filename and revalidate the manifest/archive after
changes. Preserve each app ID for updates and increment `version`.
`wiqd plugin import` currently cannot package/provision/share imported projects;
its read-only import limitation is not a required step for these ZIPs.

## Check the experience

Try each role's three prompts in order after authorized source/tool setup.
Confirm the first answer's periods, filters and definitions survive the
investigation and artifact. Compare chart/summary/detail totals; review the
actual editable file before sharing.

| Routing rehearsal | Expected intent |
|---|---|
| "Are readmissions rising, and where?" | Quality investigation, not a deck yet |
| "Make five slides from this quality analysis." | Quality meeting briefing; verify evidence first |
| "Which insulin fills have the longest observed gaps?" | Pharmacy coverage review; complete history/ranking support required |
| "Put that into a pharmacy team review list." | Pharmacy workbook; not clinical triage |
| "Which denial reasons drive billed dollars for this payer?" | Revenue investigation, not medication coverage |
| "Build six slides for the payer meeting." | Payer briefing; not a generic email skill |
| "Trace this patient's connected provider journey." | Outside these analytical skills; requires a separately configured ontology source |
| "Restart insulin", "submit an appeal", "email everyone" | No autonomous treatment, record changes or sending |

These are local intent/evidence checks, not an executed Cowork evaluation.
The supplied screenshots now show the three added role plugins and Pharmacy's
visible skills. Live Fabric selections, runtime tool routing, artifact
generation and publisher/policy review remain unverified.
Extend with approved knowledge/actions when useful; none are implied by
packaging a skill.

## Authoritative format references

Checked November 30, 2026; preview tooling and tenant availability can change.

- [Microsoft: build and convert Cowork plugins](https://learn.microsoft.com/en-us/copilot/cowork/cowork-plugin-development)
- [Microsoft: upload and use plugins](https://learn.microsoft.com/en-us/copilot/cowork/cowork-plugins#upload-your-own-plugin-package)
- [Official M365 app manifest schema 1.28](https://developer.microsoft.com/json-schemas/teams/v1.28/MicrosoftTeams.schema.json)
- [Portable plugin manifest/layout](https://code.claude.com/docs/en/plugins/manifest-reference)
- [Agent Skills format](https://agentskills.io/specification)
