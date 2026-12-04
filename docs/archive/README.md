# Historical assets for owner review

These are retained files, **not approved parts of the current walkthrough**.
No executable asset has been deleted. Restore or remove a candidate only after
the repository owner reviews its purpose.

| Original path | Retained location | Why review it |
|---|---|---|
| `demo_3d_story/nancy_white_story.html` | [Nancy story](demo_3d_story/nancy_white_story.html) | Historical Foundry-centered clinical-action and outcome narrative, outside the current analytical demo |
| `demo_3d_story/sarah_johnson_story.html` | [Sarah story](demo_3d_story/sarah_johnson_story.html) | Historical Foundry-centered medication/clinical-action narrative, outside the current analytical demo |

Before moving these pages, repository reference checks found no launcher,
notebook, pipeline, script, or package-manifest consumer of their paths. The old
root README mentioned their directory only as historical material. The pages
use external browser libraries, not relative source assets; moving them does
not make those external dependencies supported or safe to rely on.

Their contents are preserved for review, not rewritten to imply that Studio
or Cowork implements their stories. GitHub displays HTML source rather than
running it. Treat the proposed actions and numeric outcomes as historical
narrative, not verified agent results, clinical guidance, or a runnable lab.

## Assets deliberately not quarantined

Deployment helpers, ontology/graph definitions, healthcare knowledge documents,
RTI assets, and the legacy combined HLS agent are retained at functional paths.
They have active consumers or need a broader dependency review; their names or
upstream origin are not enough reason to remove them.

Older conceptual diagrams are retained in
[`images/architecture/reference`](../images/architecture/reference), not used
as the current architecture. See the [repository map](../README.md) and
[active learning path](../../README.md).
