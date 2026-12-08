# Module 2: Explore the data foundation

**Goal:** follow one record flow from raw files to curated analytics.
You need a deployed or existing foundation from [Module 1](01-deploy-fabric.md).
This is an inspection exercise; do not rerun ETL to read it.

```mermaid
flowchart LR
    G[Synthetic generator] --> C[CSV files]
    C --> B[Bronze raw]
    B --> S[Silver Stage: clean]
    S --> O[Silver ODS: enrich]
    O --> D[Gold: dimensions and facts]
    D --> M[Semantic model: measures]
    D --> R[Ontology: supported relationships]
```

*Data-lineage illustration, not run evidence.* Follow the same synthetic
patient/encounter identifiers across the inspected layers, checking fact grain
and current versus historical dimension versions. Relationship paths do not
calculate the semantic model's governed metric denominators.

## 1. Locate the four lakehouses

In the Fabric workspace, open each lakehouse's **Tables** area.

| Lakehouse | Purpose | What to inspect |
|---|---|---|
| `lh_bronze_raw` | Raw ingestion | Source CSVs under **Files** and ingested Delta tables |
| `lh_silver_stage` | Cleaning and deduplication | Cleaned transactional records |
| `lh_silver_ods` | Enriched operational data | Reference joins and derived business columns |
| `lh_gold_curated` | Analytics-ready data | Dimensions, facts, and adherence/readmission aggregates |

Start with patient and claim data. Look at column names and a small synthetic
preview; do not export an entire patient population to explain the flow.

## 2. Inspect the notebook chain

**The launcher and the ETL notebooks have different jobs.** The launcher imports,
configures, and runs the foundation; the deployed notebooks below implement the
data transformations. You do not need to run each one again to continue the lab.

Open the notebooks **without selecting Run all**.

| Notebook | Read for |
|---|---|
| **`01_Bronze_Ingest_CSV`** | CSV-to-Delta ingestion and full/incremental handling |
| **`02_Silver_Stage_Clean`** | Validation, cleaning, and deduplication |
| **`03_Silver_ODS_Enrich`** | Reference-data enrichment |
| **`06a_Create_Gold_Lakehouse_Tables`** | Gold table definitions |
| **`06b_Gold_Transform_Load_v2`** | Star-schema loading, dimension history, and fact merges |

The numbering is inherited from the source assets; there are no missing learner
modules to find. Review default/attached lakehouse configuration, but do not
change it on an existing workspace to match a screenshot.

## 3. Follow a pipeline run

1. Open `PL_Healthcare_Master` and select a successful run.
2. Inspect `Check_Load_Mode`: full and incremental loads take different branches.
3. Open the child full-load pipeline activity details. Follow **Bronze_Ingest >
   Silver_Stage_Clean > Silver_ODS_Enrich > Create_Gold_Tables > Gold_Star_Schema**.
4. For an existing incremental run, also inspect **Finalize_Incremental_Batch**.
   Completed files are archived only after the ETL chain succeeds.
5. Open `lh_gold_curated` and preview `dim_patient`, `fact_encounter`, and
   `fact_claim`. Identify dimensions versus events/facts.

The master pipeline defaults to **full**. A full rebuild can replace data; do
not trigger a run merely to inspect the diagram.

## Checkpoint

Explain where raw data lands, where it is cleaned/enriched, and which Gold
tables feed the next modules. Confirm the inspected pipeline activities
succeeded and the expected Gold tables contain rows.

If a table is missing, inspect the first failed upstream activity and its
lakehouse binding with the owner. An empty downstream report is not necessarily
an agent-routing problem.

The [source workspace artifacts](../workspace) and
[data lifecycle reference](../docs/reference/DATA_LIFECYCLE.md) are available
when you need implementation detail.

[Previous: deploy Fabric](01-deploy-fabric.md) | [Next: model inspection and Prep for AI](03-prepare-semantic-model-for-ai.md)
