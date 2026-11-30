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
`skills/<name>/SKILL.md` files, paste-ready prompts and original icons.
The PNGs are 192x192 color and 32x32 white-on-transparent outline, with editable
SVG sources. This is original demo artwork, not Microsoft branding/endorsement.
No patient reports, connectors, scripts, document engines or marketplace are
bundled.

## Before trying the workflows

Use an approved Agent Skills host and a Microsoft 365 Copilot/Cowork-enabled
tenant for the M365 path. Configure authorized Fabric data access separately
to the published **HealthcareAnalyticsAgent / HealthcareDemoHLS**. Apply and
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

## Portable source is not an M365 app package

Copy one whole role directory for portable-source authoring. An archive of
that directory would be a **source ZIP**, not something to upload as an
installable Microsoft 365 app. Native packages require `manifest.json`,
`agentSkills[]`, skill files and the app icons, with tenant-specific developer
metadata and any authentication reviewed before packaging.

Microsoft documents **Agents Toolkit 1.1.12+** as a conversion route. In a
separate output directory, with real developer URLs supplied by the owner:

```powershell
atk import openplugin --path .\cowork\plugins\quality-leader --output .\.local\quality-m365 --privacy-url $PrivacyUrl --terms-url $TermsUrl --website-url $WebsiteUrl
```

Those variables must contain your authentic HTTPS privacy, terms and website
URLs; they are prerequisites, not bundled working values. Repeat for another
role only when wanted. Review the generated `appPackage\manifest.json`,
developer identity, GUID/version, `agentSkills` folder entries and icon paths.
Use this role's `color.png` and `outline.png` if conversion generates placeholders.
The conversion produces a `devPreview` manifest: align schema/version with the
target channel before validating/package creation. A separately added connector
needs genuine registration, consent and authentication; generated auth
references are placeholders, not credentials. Don't invent `.mcp.json` just
to make conversion pass.

After that review, Microsoft's packaging command is:

```powershell
atk package --manifest-file .\.local\quality-m365\appPackage\manifest.json --output-package-file .\.local\quality-m365\appPackage\build\appPackage.zip --output-folder .\.local\quality-m365\appPackage\build
```

Keep generated projects out of source control (for example under gitignored
`.local\`). Packaging, upload, sharing, consent and installation are separate
steps, none performed here. **`wiqd plugin import` currently supports only
validate/show/list**, not package/provision/share for imported projects; do not
chain it into a deployment recipe.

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
Live Fabric selections, Cowork import, tool routing and artifact generation
remain unverified. The installed local `atk` failed at startup even for
`--version`; no conversion/package test was possible here. JSON/frontmatter,
paths and icons can be checked locally without it. Extend with approved
knowledge/actions when useful; none are implied by packaging a skill.

## Authoritative format references

Checked November 30, 2026; preview tooling and tenant availability can change.

- [Microsoft: build and convert Cowork plugins](https://learn.microsoft.com/en-us/copilot/cowork/cowork-plugin-development)
- [Portable plugin manifest/layout](https://code.claude.com/docs/en/plugins/manifest-reference)
- [Agent Skills format](https://agentskills.io/specification)
