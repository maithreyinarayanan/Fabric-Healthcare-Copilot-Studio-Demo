# Module 2: Optional - explore the data foundation

- **Outcome:** explain how one synthetic record reaches Gold and the AI sources.
- **Who:** Fabric builder, with the Copilot builder at the handoff.
- **Before:** a verified or owner-approved existing foundation from [Module 1](01-deploy-fabric.md).

**This is an optional learning tour, not a deployment step.** If your goal is
to build data agents, [continue to Module 3](03-prepare-semantic-model-for-ai.md).
Read on if you want to understand the notebooks, pipelines and data sources.

**Inspect only.** Do not rerun ETL, trigger a full load or change lakehouse
bindings to follow this module.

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

Follow one synthetic patient/encounter through these layers. Inspect the
semantic model for measures and the ontology for connected-record paths.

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

**You should see:** source files, cleaned/enriched records and populated Gold
dimensions/facts. **If not:** inspect the corresponding successful run with
the owner before treating the foundation as ready.

## 2. Inspect the notebook chain

**The launcher and the ETL notebooks have different jobs.** The launcher imports,
configures, and runs the foundation; the deployed notebooks below implement the
data transformations. You do not need to run each one again to continue the lab.

Open the notebooks **without selecting Run all**.

### `NB_Generate_Sample_Data` - generate the fixture

- **Trigger:** launcher Cell 6, before ETL.
- **Flow:** synthetic fixture → CSVs in `lh_bronze_raw/Files/`, including reference metadata.
- **Inspect:** actual child run and generated files, not just a printed message.

### `01_Bronze_Ingest_CSV` - ingest raw data

- **Trigger:** child-pipeline activity **Bronze_Ingest**.
- **Flow:** base CSVs → Bronze raw/reference Delta tables.
- **Inspect:** `patients_raw`, `claims_raw` and required reference tables.

### `02_Silver_Stage_Clean` - clean and deduplicate

- **Trigger:** **Silver_Stage_Clean**, after Bronze.
- **Flow:** Bronze transactions → cleaned tables in `lh_silver_stage`.
- **Inspect:** `patients_clean`, `claims_clean` and the activity result.

### `03_Silver_ODS_Enrich` - add reference context

- **Trigger:** **Silver_ODS_Enrich**, after cleaning.
- **Flow:** cleaned records + Bronze references → enriched tables in `lh_silver_ods`.
- **Inspect:** `patients_enriched`, `claims_enriched` and the source joins.

### `06a_Create_Gold_Lakehouse_Tables` - define Gold tables

- **Trigger:** **Create_Gold_Tables**, after enrichment.
- **Flow:** table definitions → Gold Delta table structures.
- **Inspect:** required table structures; creation alone does not populate them.

### `06b_Gold_Transform_Load_v2` - load the star schema

- **Trigger:** **Gold_Star_Schema**, after table creation.
- **Flow:** enriched data + references → Gold dimensions, facts and aggregates.
- **Inspect:** populated `dim_patient`, `fact_encounter`, `fact_claim`; keys, grain and merge results.

The numbering is inherited from the source assets; there are no missing learner
modules to find. Review default/attached lakehouse configuration, but do not
change it on an existing workspace to match a screenshot.

Some inherited notebook introductions describe **manual execution** or older
warehouse procedures. They are implementation context, not extra learner
steps. Follow this launcher's orchestrated lakehouse route; do not run those
commands or rebind a working notebook just because its introduction says so.

**You should see:** the five ETL notebooks in that order. The jump from
**03 to 06a/06b is intentional inherited asset naming**, not a missing module.
**If not:** compare deployed items and pipeline bindings with the owner; do
not rename the assets or create guessed missing notebooks.

## 3. Follow a pipeline run

1. Open `PL_Healthcare_Master` and select a successful run.
2. Inspect `Check_Load_Mode`: full and incremental loads take different branches.
3. For the launcher's `load_mode=full` run, open **Execute_Full_Load**, then
   the child **PL_Healthcare_Full_Load** run details. Follow **Bronze_Ingest >
   Silver_Stage_Clean > Silver_ODS_Enrich > Create_Gold_Tables > Gold_Star_Schema**.
4. Inspect the final **Finalize_Incremental_Batch** activity. It follows the
   Gold load in the child pipeline; its archive behavior applies to incremental
   batches, not a second full-load generator. Do not start a batch for this lesson.
5. Open `lh_gold_curated` and preview `dim_patient`, `fact_encounter`, and
   `fact_claim`. Identify dimensions versus events/facts.

The master pipeline defaults to **full**. A full rebuild can replace data; do
not trigger a run merely to inspect the diagram.

**You should see:** success for the selected master run **and its required
child activities**, with rows in the expected Gold tables. **If not:** open
the first failed activity and inspect its lakehouse/source binding with the
owner. A green outer run or an empty downstream report is not enough.

## 4. Locate the AI handoff

- **Launcher Cell 8:** creates/binds and refreshes `HealthcareDemoHLS` from
  Gold. In Module 3, you inspect its measures and manually save Prep for AI.
- **Launcher Cell 9:** attempts the definition-backed ontology and its selected
  graph setup, then runs `NB_Deploy_Graph_Model`. In Module 4, inspect actual
  bindings and a supported path, not just item presence.
- **Inherited agents:** Cells 9-11 configure/check `HealthcareHLSAgent` and
  `HealthcareOntologyAgent`. They are **not** the Analytics and Relationship
  data agents you manually configure in Module 5.

The semantic model supplies **governed measures and denominators**; the ontology
supplies **supported relationship paths**. They share curated data, not an
interchangeable query surface.

## You should see

Explain where raw data lands, where it is cleaned/enriched, and which Gold
tables feed the next modules. Confirm the inspected pipeline activities
succeeded and the expected Gold tables contain rows.

If a table is missing, inspect the first failed upstream activity and its
lakehouse binding with the owner. An empty downstream report is not necessarily
an agent-routing problem.

The [source workspace artifacts](../workspace) and
[data lifecycle reference](../docs/reference/DATA_LIFECYCLE.md) are available
when you need implementation detail.

[Back: deploy Fabric](01-deploy-fabric.md) | **[Continue: Module 3 - model and Prep for AI](03-prepare-semantic-model-for-ai.md)**
