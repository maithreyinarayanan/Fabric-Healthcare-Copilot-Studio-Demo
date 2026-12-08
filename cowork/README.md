# Healthcare leaders in Cowork

**Required for the Revenue Cycle journey.** Run Revenue Cycle Leader and review
its six-slide payer-meeting deck after the required Studio scorecard.
Quality and Pharmacy remain reference personas. Cowork has its own licensing,
funding and authorized Fabric IQ/PowerPoint connections. Publishing a Studio
agent does not configure it, and a published Studio channel is not a prerequisite. See
[readiness](../lab-guide/00-prerequisites.md#studio-package-and-cowork-readiness) and
[cleanup](../lab-guide/09-cleanup.md).

The idea here is the same as the
[Copilot Studio demos](../solutions/FabricMCSDemos/README.md): Fabric does the
data analysis, and Cowork helps turn it into something the team can use.

If you're preparing for a quality meeting, start with the readmission trend,
take a closer look at where it's changing, then ask Cowork to put the findings
into slides. The pharmacy and revenue cycle plugins follow that same approach,
with their own questions and outputs.

## Pick a role

| Icon | Role | Start here when you want to... | Download |
|---|---|---|---|
| ![Quality Leader shield and outcomes pulse](plugins/quality-leader/color.png) | [Quality Leader](plugins/quality-leader/README.md) | Review readmission changes and prepare the quality meeting | [Quality Leader ZIP](packages/Quality_Leader_Cowork.zip) |
| ![Pharmacy Leader capsule and coverage marks](plugins/pharmacy-leader/color.png) | [Pharmacy Leader](plugins/pharmacy-leader/README.md) | Look at medication coverage and put together a pharmacy review list | [Pharmacy Leader ZIP](packages/Pharmacy_Leader_Cowork.zip) |
| ![Revenue Cycle Leader claim and payment coin](plugins/revenue-cycle-leader/color.png) | [Revenue Cycle Leader](plugins/revenue-cycle-leader/README.md) | Review a payer's claims and denials before a meeting | [Revenue Cycle Leader ZIP](packages/Revenue_Cycle_Leader_Cowork.zip) |

## Get started

Open **Plugins** in the left navigation, select the **Cowork** tab, then
**Add > Upload**. Choose the ZIP for the role you want to try.

![Copilot Plugins page with Cowork selected and Add menu open to Upload](../docs/images/cowork/upload-menu.png)

After uploading, look for the role under **Added**. In the setup below,
**Fabric IQ is already added**, so there's no need to add it again.

![User's Added plugins: Revenue Cycle Leader, Quality Leader, Pharmacy Leader and existing Fabric IQ](../docs/images/cowork/added-role-plugins-fabric-iq.png)

Open a role to see its skills and check that it's enabled. Here, Pharmacy Leader
shows `medication-coverage-review` and `pharmacy-review-list`.

![Pharmacy Leader details showing both packaged skills and the enabled toggle](../docs/images/cowork/pharmacy-plugin-skills.png)

If you don't have Fabric IQ yet, add the authorized connection separately.
Check that you can access the intended **HealthcareAnalyticsAgent /
HealthcareDemoHLS** data, and that Cowork has the Excel and PowerPoint tools
for the outputs you want. The plugins don't grant those permissions. For
diagnosis, named-medication and fill questions, follow the
[Analytics setup](../docs/reference/DATA_AGENT_GUIDE.md) to enable the required fields.

Keep initial sharing to **Only you** if prompted. The screenshots show the
plugins added; they don't show completed data queries or generated Office files.
Microsoft's [upload steps](https://learn.microsoft.com/en-us/copilot/cowork/cowork-plugins#upload-your-own-plugin-package)
are also there if your tenant's menus look different.

## Try it

Open one of the role walkthroughs and paste its three prompts in order. Start
with the question, follow the part you want to investigate, then ask for the
meeting deck or review list.

| Walkthrough | What the last prompt asks for |
|---|---|
| [Quality meeting](plugins/quality-leader/README.md#try-it) | Five slides on what changed, where it's happening and what to investigate |
| [Pharmacy review](plugins/pharmacy-leader/README.md#try-it) | An Excel review list with fill history, monthly trends and drug-class views |
| [Payer meeting](plugins/revenue-cycle-leader/README.md#try-it) | Six slides with trends, denial reasons, claim examples and meeting questions |

Use the actual results from Fabric, including the period and measure
definitions. Review the output with the team before using or sharing it.
This is a synthetic-data demo for analysis and meeting preparation, not
automatic diagnosis or treatment.

## Make it your own

The linked skills in each role guide are a starting point. Adjust the questions
or the meeting/review format to fit your team. You can also add approved
knowledge sources or actions for the work that comes next. Those connections
need their own setup; uploading a role plugin doesn't add them automatically.
