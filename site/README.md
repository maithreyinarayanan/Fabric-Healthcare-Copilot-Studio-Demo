# Interactive Revenue Cycle journey

Static instructional content, not a tenant integration or live progress tracker.
The page uses no external scripts, fonts, analytics or build dependencies.
**[Getting started](../GETTING_STARTED.md) is the primary walkthrough.** The
site groups the same Modules 0-8 into overview cards; its card position is not
a second module numbering scheme or evidence of completion.

## Open locally

Download the repository ZIP, extract it, and open `site/index.html` with
`styles.css` and `journey.js` beside it. GitHub's HTML file view displays source,
not the rendered interactive page.

Alternatively, from the repository root run:

```sh
python -m http.server 8000 --directory site --bind 127.0.0.1
```

Open `http://127.0.0.1:8000`. Clipboard access depends on the browser and secure
context; failures show a manual-copy instruction. With JavaScript disabled, all
stage content, expandable sections and source-guide links remain available.

## GitHub Pages

The expected URL is
`https://maithreyinarayanan.github.io/Fabric-Healthcare-Copilot-Studio-Demo/`.
It is not live merely because these files exist on a feature branch.

The repository owner must select **Settings > Pages > Build and deployment >
Source > GitHub Actions**. The workflow at `.github/workflows/pages.yml`
deploys only `site/` after relevant changes reach `main`, or when manually
dispatched on `main`. It never publishes pull-request code or the repository's
other content. A protected `github-pages` environment may need owner approval.

After merging, check the **Publish Revenue Cycle journey** workflow and open
its deployment URL. Do not claim publication until that deployment succeeds.
The source-guide links target `main` and become current after merge.

## Maintain the story

Keep the page consistent with the README, the SVG/Excalidraw architecture and
the Revenue Cycle runbook. Both Copilot Studio and Cowork are required, but
they have separate authorized connections and do not transfer conversation
state automatically. Studio has **one Healthcare Intelligence Agent** using
the Analytics and Relationship data agents. Revenue Cycle is Rafael's scenario,
not another Studio agent or required solution import. The outputs are a
reviewed in-chat briefing and Cowork six-slide PowerPoint; HTML generation is
not assumed for the Healthcare agent. Do not mark navigation as actual completion or
replace missing tenant evidence with illustrative content.
