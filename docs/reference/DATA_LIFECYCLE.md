# Reproducible data and deployment boundaries

Supporting reference for [deployment](../../lab-guide/01-deploy-fabric.md) and
[data exploration](../../lab-guide/02-explore-the-data-foundation.md).

## Reproducible starting data

The default generator uses **seed `42`**, **reference date `2026-11-07`**, and
**10,000 patients**. With the same code, settings and dependency versions, the
generator is intended to reproduce that starting dataset rather than use today's
date. Record resolved dependencies; seeds alone do not guarantee identity across
versions. Custom
generator settings, filters, and later batches change expected results.

The inherited HealthcareHLSAgent count check is a foundation fixture test,
not proof that either current data agent is correctly configured.

## Incremental behavior

Incremental pipeline runs create deterministic numbered daily batches.
Deployments with the same number of batches receive the same sequence of
changes. Pending files stay under `Files/incremental/` and are reused after a
retry if Silver or Gold fails.

Only after the complete Bronze-to-Gold chain succeeds are completed batches
archived under `Files/processed/`. IDs continue across batches; a later full
rebuild replays retained incremental history. Do not rebuild a working
workspace to force an older presentation's numbers.

Inspect the `load_mode` parameter before any authorized pipeline run. The
master defaults to `full`; inspecting an existing run is safer than executing
another one for learning.

## Deployment is not onboarding for an existing workspace

The [launcher](../../Healthcare_Launcher.ipynb) defaults to this public repository's
`main` and resolves the chosen published ref once to an immutable commit.
Every active download uses that revision, including graph/RTI fallbacks.
Choose an approved published candidate branch when changes are not yet on main.
The [YAML](../../deployment.yaml) has separate settings and is advanced artifact
configuration, not a second end-to-end deployment route.

The launcher is only for new isolated empty-workspace deployments. It refuses
existing model/report replacement and incompatible ontology recreation; it no
longer deletes RTI items by name/prefix when streaming is off. Inactive RTI
definitions may remain, but those workloads are not run. These guards do not
make rerunning a partial deployment or toggling extensions safe.
Use [recovery and cleanup](../../lab-guide/08-reconcile-and-cleanup.md), not a non-empty override.

The foundation includes inherited combined-agent/ontology assets.
`HealthcareAnalyticsAgent`, `HealthcareRelationshipAgent`, and the custom
Studio orchestrator require the manual guide steps. Uploaded healthcare
reference documents do not automatically become Studio knowledge.

## Illustrations and retained sources

`diagrams` and `docs/ontology_graph_3d.html` are inherited conceptual
illustrations, not the current Studio/Cowork architecture or proof of a working
path. Use the root README for the active architecture.

Historical story pages are preserved under
[review-before-delete](../archive/README.md), outside the
learner route. Do not use their proposed clinical actions or outcome narratives
as evidence that this demo performs those actions.
