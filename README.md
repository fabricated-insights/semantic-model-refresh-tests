# Semantic model refresh tests

The models, the test harness and the results behind my Substack series on what a Power BI semantic model needs during refresh and when users query it.

Compare any two models on the compare page: https://fabricated-insights.github.io/semantic-model-refresh-tests/

- Part 1: [Power BI Pro vs F64 1:0](https://fabricatedinsights.substack.com/p/power-bi-pro-vs-f64-1-0-why-your). A small model that refreshes on Pro fails on Fabric.
- Part 2: [Why Pro won [sometimes]: what bad practices cost your semantic model refresh](https://fabricatedinsights.substack.com/p/why-pro-won-sometimes-what-bad-practices). This repo.
- Part 3 (coming): the query side. Its results and the lab notes are already here: `docs/lab-findings.md` and `docs/lab-findings-queries.md`.

## What is in this repo

I took one clean Contoso model (v00), made copies with one change each, and built a "kitchen sink" model (v99) with all the changes at once. Every model was refreshed in the Power BI service:

- on F64, where workspace monitoring records the peak memory of each refresh
- on Premium Per User (100 GB per model), measured with an XMLA trace
- on Pro, where the result is pass or fail and a duration
- on F2, where the result is pass or fail, and a failure reports the memory used and the limit

The data comes in two sizes: 1M orders (2.35M sales rows) and 10M orders (23.7M sales rows). A Fabric notebook ran the refreshes and recorded every one of them; there are more than 1,100 in `results/`.

## Folder layout

| Path | What it is |
|---|---|
| `models/<model>/` | One Power BI project per model: `<model>.pbip`, the semantic model (`.SemanticModel`, TMDL) and its default report (`.Report`) |
| `harness/refresh-harness.Notebook/` | The Fabric notebook that updates a workspace from Git, refreshes a model and records the result |
| `harness/harness-queue.DataPipeline/` | A Fabric pipeline that runs the notebook once per entry of a queue |
| `harness/run_variant.py` | Local driver: starts one notebook run and pulls its results into `results/` |
| `harness/run_queue.py` | Local driver for queues: start, status, collect |
| `harness/load-lakehouse.Notebook/` | Loads the data into a lakehouse, for the SQL source test |
| `results/harness-runs.csv` | One row per refresh run by the harness |
| `results/harness/<run id>/` | Per run: `summary.md`, `status.json` and the monitoring or trace extracts |
| `results/queues/` | The queue definitions the pipeline ran |
| `results/monitoring-*.csv` | Refreshes from before the harness, exported from workspace monitoring |
| `results/sql-endpoint-query-log.csv` | The SQL statements the lakehouse SQL endpoint received during the source test |
| `analysis/refresh-memory.kql` | KQL to read the peak memory of your own refreshes from workspace monitoring |
| `analysis/export-sql-query-log.py` | Exports the SQL endpoint query log |
| `docs/harness.md` | How the harness works, its parameters and its limits |
| `docs/lab-findings.md` | The lab notes: every refresh finding with its numbers and runs |
| `docs/lab-findings-queries.md` | The query side: what the models cost when users open reports (Part 3) |
| `docs/data-1m-profile.md` | Row counts and value ranges of the 1M data |
| `docs/screenshots/` | Refresh failures and Capacity Metrics views as the service showed them |
| `models/<model>/<model>-workload.Report/` | The query workload report of a model: the pages the query test opened (Part 3) |
| `reports/` | The generator and spec of the workload reports, their DAX queries and their validation |
| `results/query-*.csv` | The query test results (Part 3) |
| `analysis/query-perf.kql` | KQL for the query side |
| `site/` | The compare page; `site/build_data.py` builds its data from `results/`, `docs/lab-findings.md` and `site/models.yaml` |

## The models

| Model | What it changes |
|---|---|
| v00-baseline | The clean reference model: star schema, typed columns, no calculated columns or tables, single direction relationships, Auto date/time off |
| v18-pq-10m-summary | v00 plus one small table aggregated in Power Query from the 10M Sales file |
| v19-pq-heavy-10m | v00 plus five Power Query analyses on the 10M data (merges, Group By with distinct counts, rankings, a self join) |
| v19a-rfm-only | v19 with only its customer RFM analysis, on 10M |
| v19b-rfm-only-1m | v19a on 1M |
| v20-pq-sort | v00 plus two sorts of Sales in Power Query |
| v21-pq-group-by | v00 plus one summary table built with a Group By in Power Query |
| v22-dax-calc-columns | v00 plus eight calculated columns on Sales |
| v23-dax-calc-tables | v00 plus four calculated tables |
| v24-bidirectional | Sales to Customer filters in both directions |
| v24a-second-fact | v00 plus a second fact table, Orders (control for v24b) |
| v24b-second-fact-bidirectional | v24a with Sales to Customer in both directions |
| v25-many-to-many | v00 plus a customer segment table related to Sales many to many |
| v26-bad-dax | Five measures rewritten in common bad DAX patterns; same numbers |
| v27-high-cardinality-visuals | v00 with an extra report page of high cardinality visuals; the model is unchanged |
| v28-types-all-text | Almost every column loaded as text |
| v29-keys-as-text | Key columns loaded as text |
| v30-double-instead-of-fixed | Price and cost columns as decimal number instead of fixed decimal |
| v31-calc-columns-row | v00 plus 32 calculated columns that work row by row |
| v32-calc-columns-aggregate | v00 plus 30 calculated columns that aggregate |
| v33-auto-date-time | Auto date/time on, Date table marked |
| v34-auto-date-time-no-date-table | Auto date/time on, Date table not marked |
| v35-calc-tables-four-copies | v23 with four copies of the Sales rows in a calculated table, on 10M |
| v36-calc-summary-month-grain | v23 with the summary calculated table by month instead of year, on 10M |
| v99-kitchen-sink | Every change at once |
| v99a to v99q | The kitchen sink taken apart. v99a removes the large calculated tables and the flat table; v99b to v99j add parts back one by one (v99h and v99i add `Table.Buffer` to the staging queries); v99k removes every `Table.Buffer`; v99l to v99q split v99k into its calculated columns and its Power Query steps |

## Deploy a model from Git and refresh it

You need a Fabric or Premium workspace connected to a GitHub or Azure DevOps repo that holds this one (Workspace settings, Git integration).

1. Fork or copy this repo.
2. In the workspace, connect Git to your copy, folder `models` (or the repo root if you also want the harness items). Update from Git creates the semantic models and their reports.
3. The models download the data from the releases of this repo (`fnLoadParquet` in each model's `expressions.tmdl`): `data-1m-v1` and `data-10m-v1` as Parquet, `data-1m-csv` and `data-10m-csv` as CSV. On the first refresh, set the data source credentials of `https://github.com` to Anonymous in the semantic model settings.
4. Refresh the model in the service. To see its peak memory, turn on workspace monitoring (F64 or another Fabric capacity) and run `analysis/refresh-memory.kql` in a KQL queryset on the monitoring database.
5. The data size is the `DataTag` parameter in `expressions.tmdl`: `data-1m-v1` or `data-10m-v1`. Change it in TMDL and commit, not in the service, so the workspace and Git stay the same.

### Switch the source

Every model has a `SourceType` parameter in `expressions.tmdl`. It changes only where the rows come from; everything after `fnLoadParquet` is the same for every source.

| `SourceType` | Reads |
|---|---|
| `parquet` (default) | The Parquet files of the release, with `Binary.Buffer`, as measured in the lab |
| `parquet-nobuffer` | The same files without `Binary.Buffer` |
| `csv` | The same data as CSV files, from the releases `data-1m-csv` and `data-10m-csv` |

The CSV files come from the same github.com address as the Parquet files, so the Anonymous credential covers both.

The SQL source of the test is on the branch `sql-switch`: the same models with a fourth value, `sql`, which reads the tables from a lakehouse through its SQL endpoint. It is on a branch because a model that contains a SQL source asks for SQL credentials in the service even when it reads Parquet. To use it:

1. Create a lakehouse named `lab_data` with schemas enabled, in the workspace where `harness/load-lakehouse.Notebook` runs, and run the notebook. It writes the tables to the schemas `data_1m` and `data_10m`.
2. Connect your workspace to the branch `sql-switch`.
3. In each model's `expressions.tmdl`, set `SqlEndpoint` to your lakehouse's SQL analytics endpoint (it holds the placeholder `your-sql-endpoint.datawarehouse.fabric.microsoft.com`), `SqlDatabase` to the lakehouse name, and `SourceType` to `sql`. Commit, then Update from Git.
4. In the semantic model settings, sign in to the SQL data source with an account that can read the lakehouse.

To run the harness itself, see `docs/harness.md`. It needs your own IDs in place of the placeholders below.

### IDs to fill in

I replaced the IDs of my lab with placeholders. Fill in your own before you run the harness:

| Placeholder | Where | What |
|---|---|---|
| `<F2-workspace-id>`, `<F64-workspace-id>`, `<PPU-workspace-id>`, `<Pro-workspace-id>` | `WORKSPACES` in `harness/run_variant.py` and in `harness/refresh-harness.Notebook/notebook-content.py` | The workspace of each capacity you test on |
| `<F64old-workspace-id>`, `<F2-csv-workspace-id>`, `<F2-sql-workspace-id>`, `<F64-NE-workspace-id>`, `<F64-NE-csv-workspace-id>` | the notebook's `WORKSPACES` | Workspaces of the earlier runs and the source test; you need them only to repeat those |
| `<sql-connection-id>` | `SQL_CONNECTION` in the notebook | The cloud connection for the lakehouse SQL endpoint (source test only) |
| `<lakehouse-sql-endpoint-host>` | `SQL_PATH` in the notebook, `HOST` in `analysis/export-sql-query-log.py` | The SQL endpoint of your lakehouse (source test only) |

The same placeholders appear in `results/`, where they stand for my workspaces.

## Where the numbers in Part 2 come from

Every refresh number is a row in `results/harness-runs.csv`, or in `results/monitoring-refreshes.csv` for the 49 refreshes before the harness. Rows with an error text about a privacy level failed on a credential setting, not on the model, and were rerun; leave them out. Memory is in MB, and 1 GB is 1,024 MB.

| Part 2 | Source |
|---|---|
| How I tested: the refresh count | All rows of `harness-runs.csv` and `monitoring-refreshes.csv` |
| The four sizes of one model | Stored size: `model_size_mb` where `model_size_source` is a Backup step. In memory: `size_after_mb`. Peak during refresh: `peak_mb`. The .pbix size is the size of the saved file and is in no CSV |
| Taking the kitchen sink apart, the waterfall | `peak_mb` and `pq_peak_mb` of v99 and v99a to v99q, `capacity` F64 and PPU |
| `Table.Buffer` as the last drop | v99g, v99h, v99i, v99j; the F64 failure is `docs/screenshots/f64-v99i-buffer-stg-sales-resource-governance.png` |
| Two sorts and one Group By take the clean model off F2 | v00, v20, v21: `result` on F2, `peak_mb` on F64; `docs/screenshots/f2-v20-pq-sort-resource-governance.png` |
| The source test | Rows with `source_type_readback` parquet, parquet-nobuffer, csv and sql on the capacities F64-NE, F64-NE-csv and F64-NE-api, and the csv and sql rows on F2. What folded: `results/sql-endpoint-query-log.csv`, statements tied to a run by `harness_run_id` |
| What each single bad practice costs | v22 to v36 against v00, `peak_mb` and `pq_peak_mb` on F64 and PPU, per `data_tag` |
| The baseline noise band | All refreshed v00 rows on F64, per `data_tag` |
| The parallelism spike test | v24, v29, v32 in queue `cf27e5d0` (`pipeline_run_id`), `parallelism_requested` 1 and 6 |
| The kitchen sink at parallelism 1 and 2 | v99 in queue `5a3bb3c9`, `parallelism_requested` 1 and 2 |
| Measure your own model | `analysis/refresh-memory.kql` |

Every run before 2026-11-23 used `maxParallelism` 6; their `parallelism_requested` is empty.

The CSVs also hold runs that Part 3 uses. I kept them whole so the counts add up.

## License

MIT, see `LICENSE`.
