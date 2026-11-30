# Refresh memory lab: findings

A summary of the lab in this repository, written as input for an article on how semantic model design drives peak refresh memory and the Fabric capacity a model needs. Every number below comes from a measured run. Details per model are in `models/<model>/README.md`.

## The question

A customer had a semantic model of 124 MB. It refreshed on a Pro workspace but failed on F2, F4 and F8, where a model may use at most about 3 GB during refresh. The lab set out to reproduce that and to find which design choices drive refresh memory.

## Setup

- Data: Contoso sales data as Parquet files in GitHub releases. `data-1m-v1` has 2.35M sales rows, `data-10m-v1` has 23.7M.
- Source: `Web.Contents` to github.com plus `Parquet.Document` over `Binary.Buffer`. This source cannot fold, so every Power Query step runs in the Power Query engine. All findings 1 to 12 are from this source. For finding 13 a parameter, `SourceType`, switches the same models to three other sources: the same Parquet files without `Binary.Buffer`, the same data as CSV files (releases `data-1m-csv` and `data-10m-csv`), and the same tables in a Fabric lakehouse read through its SQL endpoint (`Sql.Database`).
- Baseline (v00): a clean star schema. Sales fact, Customer, Product, Store, Date, Currency Exchange. Typed columns, no calculated columns or tables, single direction relationships, auto date/time off.
- Variants: each model folder changes one thing, or a small set of things, against the baseline or against a diagnostic parent. Each has a README with the change and its results.
- Capacities: an F2 workspace, an F64 workspace, a Premium Per User (PPU) workspace and a Pro workspace. Every model was refreshed on PPU and Pro in one pass on 2026-11-16 to 18 (see "Where each model refreshes"). A second pass on 2026-11-19 to 23 refreshed every model three times on F64, PPU and Pro and once on F2, from a Fabric pipeline (finding 12). The source tests (finding 13) ran on a second F64 trial capacity in North Europe (F64-NE), so all sources of one model were measured on the same capacity.
- Measurement on PPU: an XMLA trace of the refresh, which gives the same `ExecutionMetrics` and `Backup` numbers as monitoring on F64.
- Measurement on Pro: result and duration only, from the refresh history. Pro has no XMLA endpoint and no workspace monitoring. A failure gives the error text.
- Measurement on F64: Fabric workspace monitoring (`SemanticModelLogs`). The `ExecutionMetrics` event of each refresh gives `approximatePeakMemConsumptionKB` (peak of the whole refresh) and `mEnginePeakMemoryKB` (peak of the Power Query engine), plus duration and CPU. The `Backup` step gives the size of the committed model in bytes. Queries are in `analysis/refresh-memory.kql`.
- Measurement on F2: pass or fail only. F2 cannot carry workspace monitoring. A failure message reports "consumed memory", "memory limit" and "database size before command execution".
- Units: MB is 1,048,576 bytes and GB is 1,024 MB everywhere, for peaks, limits and model sizes. Peaks come in KB from the engine; model sizes are the `Backup` bytes divided by 1,048,576.
- Observed limits: F2 3,065 to 3,067 MB per model, F64 25,592 to 25,593 MB per model.

## Main findings

### 1. Power Query memory counts against the semantic model memory limit

In every run where Power Query does heavy work (sorts, Group By, buffers, merges), the Power Query engine accounts for 93 to 99 percent of the peak refresh memory. Failed refreshes report "Data source error" with "Resource Governance ... consumed memory". The model limit covers the whole refresh, not only what ends up in the model.

### 2. Model size does not predict refresh memory

| Model | Change vs baseline | Model size | F64 peak, median of 3 runs |
|---|---|---|---|
| v00 | none | 73 MB | 667 MB |
| v20 | two sorts of Sales in Power Query | 72 MB | 5,187 MB |
| v21 | one summary table built with Group By in Power Query | 85 MB | 3,992 MB |

v20 loads exactly the same table as the baseline. Only the row order differs. It needs almost 8 times the memory, and it fails on F2.

### 3. One common Power Query step is enough to take a clean model off F2

On the clean baseline:

- v20, two sorts of the 2.35M row fact: fails on F2, refreshes on F64.
- v21, one Group By over the fact into a small summary table: fails on F2, refreshes on F64.

A sort or a Group By has to read the whole input before it returns its first row. Steps that work row by row do not raise memory:

- v99n, every column converted to text and converted back late: peak within the run to run spread of the model without it (medians 695 vs 625 MB, v99m).
- v99p, two high cardinality columns added in Power Query: 817 MB (median).

### 4. Row by row steps cost time and CPU instead

| Model | Duration | Total CPU |
|---|---|---|
| v99m (no Power Query antipatterns) | 0.8 min | 73 s |
| v99n (text staging) | 5.3 min | 339 s |
| v20 (sorts on the baseline) | 8.6 min, vs 0.7 for the baseline | 739 s, vs 64 for the baseline |

### 5. Antipatterns combine to more than their sum

Measured alone on top of the same model: text staging adds almost nothing, sorts reach 5.2 GB, the Group By 3.5 GB (medians of v99o and v99q). Combined in one model, where the sorts and the Group By run on text and two tables read the same staging query (v99k), the peak is 12.7 GB.

### 6. Table.Buffer on a large staging query is the extreme case

v99i adds one `Table.Buffer` to the Sales staging query, which three tables reference. It fails on F64 at the 25 GB limit. The same buffer on the Customer staging query (v99j, 105K rows) changes nothing. This pattern is rare in practice, so the article should treat it as an extreme example rather than the typical cause.

Measured on Premium Per User (100 GB per model) with an XMLA trace on 2026-11-11, the buffer is the last step over the limit, not a large effect on its own. v99g without it peaked at 23,025 MB on F64. v99i, with the Sales buffer, needs 23,893 MB, and v99h, with both buffers, 25,971 MB (runs `20261111T090350Z-v99i-1beb` and `20261111T081746Z-v99h-601b`). The v99i peak is below F64's 25 GB limit, yet v99i was cancelled on F64 at 25,604 MB. Either the peak differs between F64 and Premium Per User, or it varies from run to run by more than the 1.7 GB of headroom; with one run on each, the lab cannot tell which. What holds: the model was already at 22.5 GB before the buffer, and it sits within a few GB of F64's limit with or without it.

The repeat pass (finding 12) settles it: three runs of v99i on PPU peaked at 25,740 to 26,051 MB, all above F64's limit, against 22,918 to 23,123 MB for v99g. So the Sales buffer adds about 2.8 GB, and 23,893 MB was a low single run. v99i failed on F64 again in the pass.

### 7. Calculated columns are cheap, calculated tables are not, and they scale with data

| Model | Data | F64 peak, median of 3 runs | Outside Power Query, median | Model size |
|---|---|---|---|---|
| v00 baseline | 1M | 667 MB | about 190 MB | 73 MB |
| v22, 8 calculated columns on Sales | 1M | 685 MB | about 280 MB | 101 MB |
| v23, 4 calculated tables | 1M | 1,405 MB | about 1,070 MB | 184 MB |
| v00 baseline | 10M | 1,841 MB | about 140 MB | 778 MB |
| v23, 4 calculated tables | 10M | 13,062 MB | about 11,600 MB | 1,833 MB |

- Each calculated column takes 0.6 to 3.5 seconds to compute on 2.35M rows. Removing all eight from a heavy model changed its peak by 114 MB.
- The calculated tables (a full copy of Sales with six RELATED columns, a SUMMARIZECOLUMNS summary, a product by day CROSSJOIN, CALENDARAUTO) add about 900 MB on 1M and about 11.2 GB on 10M. On 10M that model needs F64, while the clean baseline on the same data peaks at 1.8 GB.
- "Outside Power Query" is the total peak minus the Power Query peak. The two peaks may not happen at the same moment, so treat it as an approximation; between runs it varies by up to a few hundred MB.

The size of a calculated table does not decide the refresh peak; how it is calculated does. The four calculated tables are independent of each other: each reads only imported tables (Sales, Customer, Product, Date, Store). The refresh log shows they are not built one after the other: in v35 `Product Date Grid` ran while Sales was still loading, and `Sales Copy` and `Sales Summary` both started at 12:37:07 UTC and ran side by side (99 s for the summary, 448 s for the copy). On 10M (F64; medians of the repeat pass, 2026-11-19 to 23):

| Model | Change against v23 | Peak | Model in memory after |
|---|---|---|---|
| v23 | | 13,062 MB (13,061 to 13,140, 3 runs) | 1,379 MB |
| v35 | `Sales Copy` with four copies of the Sales rows, 94.9M rows instead of 23.7M | 13,064 MB (13,062 to 13,141) | 2,803 MB |
| v36 | `Sales Summary` by month instead of year, about 3M more rows | 14,684 MB (14,682 to 14,759) | 1,406 MB |

69M more rows in a copy table doubled the model and the refresh time and left the peak unchanged. 3M more rows in the `SUMMARIZECOLUMNS` summary with three measures, one a distinct count, raised it by 1.6 GB. A large calculated table makes the model larger; a summary calculated with measures is what costs refresh memory.

### 8. Power Query has a second, separate limit

v19 builds five analysis tables in Power Query from the 10M data (merges, Group By with distinct counts, rankings, a self join) and loads only small results. On F64 it fails with a different error: "The M evaluation exceeded the memory limit ... Container exited unexpectedly with code 0x0000DEAD". Its peaks at failure were 14.0 to 23.9 GB, below the 25 GB model limit. With the self join reduced to 1M data it still fails, and in every failed run the query still running was `PQ Customer RFM`, which ranks all 1.68M customers three times. A single Power Query evaluation has its own memory limit, separate from the model limit. On Premium Per User (100 GB per model) v19 failed with the same error at 22,186 MB (2026-11-13) and again at 24,123 MB (2026-11-18), so this limit does not grow with the model limit. On Pro it failed with the same error after 202 minutes (2026-11-18). v99 used 25,958 MB of Power Query memory on PPU and refreshed, so the limit is not on the total Power Query memory of a refresh; it fits a limit per evaluation, which `PQ Customer RFM` alone exceeds. Its size was not measured and is not documented.

v19a tests this directly (F64, 2026-11-23 to 24): v19 with only `PQ Customer RFM` on 10M, the star schema on 1M. It failed with the same error in all nine runs, at parallelism 1, 2 and 6, after about 7 minutes, with total peaks of 3,318 to 3,959 MB, of which 3,315 to 3,843 MB Power Query. On PPU (100 GB per model, queue `c166545c`, 2026-11-24 to 25) it failed the same way in all nine runs, at 3,321 to 3,749 MB. So RFM exceeds the limit by itself; the 14 to 24 GB peaks of v19 were the other analyses running at the same time. v19b, the same model on 1M, refreshed in all nine runs at 470 to 1,029 MB. The peak at failure does not give the size of the limit: v20's sorts and v21's Group By each run in one table's evaluation, use 4.8 and 3.2 GB of Power Query memory, and finish. That is more than RFM's peak at failure. Two explanations fit, and the lab cannot tell them apart: the evaluation that crashed is not fully counted in `mEnginePeakMemoryKB`, or the steps use memory differently, for example a sort or Group By spilling to disk where the rankings keep everything in memory, so the limit is reached at different measured peaks. Either way, the measured peak does not predict this failure, and v19 also failed from SQL at 1.1 to 2.2 GB (finding 13).

### 9. Peak memory on a large capacity predicts the result on a small one

For every model run on both F64 and F2, the F64 peak sorted it correctly against the F2 limit of about 3,066 MB (medians of three F64 runs from finding 12):

- Below the limit, refreshed on F2: v34 (556), v33 (613), v99m (625), v00 (667), v28 (673), v30 (677), v22 (685), v24a (687), v99n (695), v24 (706), v24b (727), v29 (766), v32 (803), v99p (817), v25 (902), v31 (990), v23 (1,405), v18 (1,583), v00 on 10M (1,841).
- Above the limit, failed on F2: v99q (3,562), v21 (3,992), v20 (5,187), v99o (5,307), v99l (12,879), v99k (13,034), v35 on 10M (13,064), v36 on 10M (14,684), v99a (16,022).

The twelve 1M models from v24 to v34 and the two 10M models v35 and v36 were run on F2 on 2026-11-18 to test this. All fourteen came out as their F64 peak predicted.

The repeat pass ran all 40 models once more on F2 on 2026-11-19 to 20. All 40 came out as their F64 peaks predicted: 20 refreshed, 20 failed. The F2 runs with CSV and SQL sources (finding 13) followed their F64-NE peaks too. v21 and v99q from SQL peak at 2,761 and 2,805 MB and refreshed on F2, where the same models from Parquet and CSV fail.

This gives a practical method: refresh on a capacity with monitoring, read the peak, and compare it with the per model limit of the target SKU. Use the median of a few runs, not one run: v29 peaked at 665 and 766 MB in two runs on F64 and at 5,967 MB in the third, almost all of it Power Query. That one reading is twice the F2 limit, and v29 refreshed on F2 every time it was tried (finding 12).

The peak has to fit next to the model already in memory. During a full refresh the service keeps the previous copy of the model to answer queries and replaces it when the refresh ends ([Microsoft, Data refresh in Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data); [Chris Webb, Power BI Refresh, Memory Usage And Semantic Model Scale Out](https://blog.crossjoin.co.uk/2024/07/28/power-bi-refresh-memory-usage-and-semantic-model-scale-out/)). The lab did not measure that mechanism; it measured its effect, a limit for the refresh equal to the SKU limit minus the loaded model. v22 on 10M (F2, 2026-11-23, two rounds) refreshed from an empty model (clearValues) and failed with its model loaded: limit 1,818 MB, which is 3,066 MB minus the 1,253 MB the engine reports as "database size before command execution". v00 on 10M, with a 700 MB model, refreshed both ways. So for a model that is large compared with the SKU, compare its peak plus its in-memory size with the limit, or refresh with clearValues first. clearValues empties the model, so reports show no data until the full refresh ends, unless semantic model scale-out serves the old copy from a replica meanwhile (Chris Webb, same post). The engine counted v22 as 1,253 MB, more than the 1,030 MB the harness reads from the storage DMVs; the size in the error is the one the limit uses.

### 10. The failure message does not give the real need

"Consumed memory" in a resource governance error is where the engine stopped the refresh, a few MB to about 100 MB over the limit. It is not the memory the refresh would have needed. Example: v99l failed on F2 at 3,146 MB, but its full peak on F64 is 12,878 MB.

### 11. Pro limits the model size, not the refresh memory

The full kitchen sink model (v99) refreshed on Pro, giving a .pbix of 458 MB. On F2 it failed at 3,319 MB and on F64 it failed at the 25 GB limit, at the default `maxParallelism` 6; at 1 or 2 it refreshes on F64 (finding 14). This matches the customer case: a model that works on Pro and fails on a Fabric capacity.

A full pass on 2026-11-16 to 18 refreshed every model on Pro, one run each:

- Every 1M model refreshed, except v19, whose Power Query steps read the 10M data (below). That includes all eight others that fail on F2 (v20, v21, v99, v99a, v99k, v99l, v99o, v99q) and the five that fail on F64 at 25 GB (v99, v99b, v99c, v99h, v99i). On PPU, in the same pass, v99 and v99a to v99l peak at 12.6 to 25.3 GB, almost all of it Power Query.
- On 10M, v00 refreshed (778 MB service size). v23, v35 and v36 failed with "Unable to save the changes since the new dataset of size 1094 MB exceeds the limit of 1024 MB" (2,192 MB for v35, 1,099 MB for v36). Pro ran the whole refresh first, 10 to 14 minutes, and failed when saving the result. The size in the error is 77 to 79 percent of the in-memory size the harness read on PPU right after the same model refreshed (1,382, 2,829 and 1,408 MB), so Pro checks a different measure than the backup size (1,833, 3,280 and 1,827 MB).
- v19 failed with the same Power Query error as on F64 and PPU, after 202 minutes. Pro has the limit per Power Query evaluation too (finding 8).

The repeat pass ran every 10M model on Pro once (2026-11-20 to 21). Pro refreshed the 10M models whose in-memory size after refresh, as the harness read it on F64 and PPU, is up to 1,176 MB: v00, v18, v22, v24 to v30, v33, v34, v99m and v99n. It failed v23, v31, v32, v35, v36 and v99p, which are 1,380 to 3,071 MB in memory, each with "new dataset of size ... exceeds the limit of 1024 MB". The size in the error is not a fixed share of the in-memory size: 78 to 79 percent for the calculated tables (v23 1,091 of 1,380 MB, v35 2,189 of 2,811, v36 1,099 of 1,405), 46 to 54 percent for the calculated columns (v31 1,378 of 2,940, v32 1,673 of 3,071, v99p 1,131 of 2,472). v28 and v29, with text columns, are 1,176 and 1,148 MB in memory and refreshed. So the in-memory size gives no exact way to tell whether a model fits under Pro's 1 GB. The size Pro checks was not measured directly. v20 on 10M gave no result on Pro: the harness stopped waiting for it.

So in this lab, the limits a Pro refresh ran into are the 1 GB model size and the Power Query limit per evaluation. Nothing on Pro stopped a refresh for its total memory, where F2 stops at about 3 GB and F64 at 25 GB. Pro gives no memory figures, so how much memory Pro used is not known. Durations on Pro ranged from about a third to 2.6 times the PPU duration of the same model (v99c 16 against 42 minutes, v99e 57 against 22).

On a Premium Per User workspace (100 GB per model) v99 refreshed, and an XMLA trace of the refresh measured its full peak: 26,115 MB, of which 25,958 MB is Power Query, in 20 minutes, with a 622 MB model (harness run `20261110T162110Z-v99-0db3`, 2026-11-10). That is 2 percent over F64's 25 GB limit, which is where F64 cancelled it, and 8.5 times F2's limit. Premium Per User runs on shared hardware, so this is recorded as its own capacity, PPU, and not as an F64 number.

v99h and v99i also failed on F64 and refreshed on PPU (peaks 25,971 and 23,893 MB, and 25,939 and 25,651 MB in the full pass). So did v99b and v99c: 25,684 and 25,918 MB on PPU in the full pass, and both failed on F64 when they were run there on 2026-11-18. So PPU refreshes models that F64 cannot, but in this lab only by a small margin above the F64 limit, and only for models whose peak is Power Query memory. A larger model side peak was not reached: v35 and v36 tried to push the calculated tables past 25 GB and stayed at 12.8 and 14.4 GB (finding 7). Power Query memory per evaluation is not raised by PPU at all (finding 8).

### 12. Repeat runs: large peaks are stable, small ones are not

From 2026-11-19 to 23 a Fabric pipeline refreshed every model three times on F64, PPU and Pro, and once on F2. The order was round robin, so the three runs of one model are hours apart. The table gives the median peak in MB and the range of the three runs. Runs that failed on a privacy level setting of the shared GitHub credential (a setting, not the model) were rerun and are left out. Pro gives no peak. On Pro every 1M model refreshed in all its runs, except v19, which the harness stopped waiting for (it failed after 202 minutes in the first pass). The 10M results on Pro are in finding 11.

| Model | F64 1M | PPU 1M | F64 10M | PPU 10M |
|---|---|---|---|---|
| v00-baseline | 667 (615 to 716) | 604 (551 to 666) | 1,841 (1,649 to 1,842) | 1,841 (1,650 to 1,963) |
| v18-pq-10m-summary | 1,583 (1,524 to 1,796) | 1,920 (1,834 to 2,064) | 3,089 (2,946 to 3,290) | 3,200 (2,598 to 3,677) |
| v19-pq-heavy-10m | failed, Power Query limit | failed, Power Query limit |  |  |
| v20-pq-sort | 5,187 (5,176 to 5,200) | 5,105 (4,951 to 5,156) | failed at 25 GB |  |
| v21-pq-group-by | 3,992 (3,444 to 4,016) | 3,478 (3,469 to 3,500) |  |  |
| v22-dax-calc-columns | 685 (622 to 755) | 815 (620 to 978) | 2,443 (2,399 to 2,539) | 2,247 (2,009 to 2,543) |
| v23-dax-calc-tables | 1,405 (1,405 to 1,406) | 1,406 (1,405 to 1,485) | 13,062 (13,061 to 13,140) | 13,315 (13,314 to 13,321) |
| v24-bidirectional | 706 (608 to 2,097) | 677 (614 to 760) | 1,787 (1,652 to 2,454) | 1,846 (1,841 to 1,908) |
| v24a-second-fact | 687 (664 to 726) | 816 (796 to 947) | 2,900 (2,280 to 3,098) | 2,264 (2,123 to 2,395) |
| v24b-second-fact-bidirectional | 727 (661 to 739) | 805 (794 to 866) | 2,861 (2,113 to 3,041) | 2,997 (2,125 to 3,059) |
| v25-many-to-many | 902 (798 to 1,184) | 939 (795 to 943) | 2,261 (2,224 to 2,540) | 2,309 (2,254 to 2,709) |
| v26-bad-dax | 645 (550 to 1,016) | 614 (593 to 694) | 1,849 (1,650 to 2,296) | 1,882 (1,657 to 2,673) |
| v27-high-cardinality-visuals | 569 (550 to 726) | 607 (550 to 705) | 2,300 (1,781 to 2,493) | 1,657 (1,651 to 3,082) |
| v28-types-all-text | 673 (630 to 760) | 706 (693 to 981) | 1,922 (1,922 to 2,081) | 2,253 (1,929 to 2,409) |
| v29-keys-as-text | 766 (665 to 5,967) | 728 (607 to 729) | 2,267 (2,254 to 2,609) | 1,973 (1,903 to 1,986) |
| v30-double-instead-of-fixed | 677 (614 to 683) | 758 (614 to 983) | 1,784 (1,652 to 1,792) | 2,472 (2,351 to 2,511) |
| v31-calc-columns-row | 990 (890 to 1,239) | 1,001 (938 to 1,003) | 3,623 (3,623 to 3,624) | 3,624 (3,623 to 3,624) |
| v32-calc-columns-aggregate | 803 (630 to 1,459) | 850 (802 to 868) | 4,502 (4,502 to 4,502) | 4,503 (4,502 to 4,503) |
| v33-auto-date-time | 613 (548 to 754) | 554 (554 to 608) | 1,951 (1,708 to 1,998) | 1,854 (1,786 to 2,405) |
| v34-auto-date-time-no-date-table | 556 (550 to 685) | 668 (547 to 921) | 1,653 (1,652 to 3,245) | 2,571 (1,790 to 2,627) |
| v35-calc-tables-four-copies |  |  | 13,064 (13,062 to 13,141) | 13,320 (13,141 to 13,324) |
| v36-calc-summary-month-grain |  |  | 14,684 (14,682 to 14,759) | 14,934 (14,931 to 14,937) |
| v99-kitchen-sink | failed at 25 GB | 25,952 (25,916 to 26,212) |  |  |
| v99a-no-big-calc-tables | 16,022 (16,013 to 16,034) | 16,117 (16,020 to 16,162) |  |  |
| v99b-one-sales-copy | failed at 25 GB | 26,080 (25,840 to 26,194) |  |  |
| v99c-crossjoin-only | failed at 25 GB | 26,013 (25,787 to 26,157) |  |  |
| v99d-power-query | 16,075 (16,031 to 16,076) | 16,024 (16,009 to 16,027) |  |  |
| v99e-sales-flat | 22,850 (22,822 to 22,877), 2 runs | 22,008 (20,979 to 23,036), 2 runs |  |  |
| v99f-calc-tables | 22,896 (22,863 to 22,929), 2 runs | 22,841 (22,819 to 23,156) |  |  |
| v99g-sales-copy | 22,930 (22,858 to 22,952) | 22,945 (22,918 to 23,123) |  |  |
| v99h-staging-buffers | failed at 25 GB | 25,838 (25,832 to 26,124) |  |  |
| v99i-buffer-stg-sales | failed at 25 GB | 25,773 (25,740 to 26,051) |  |  |
| v99j-buffer-stg-customer | 22,969 (22,929 to 23,051) | 23,111 (23,066 to 23,282) |  |  |
| v99k-no-buffers | 13,034 (12,864 to 13,141) | 13,152 (13,049 to 13,231) |  |  |
| v99l-no-calc-columns | 12,879 (12,841 to 13,051) | 12,901 (12,855 to 12,995) |  |  |
| v99m-baseline-pq | 625 (625 to 801) | 766 (625 to 829) | 1,718 (1,717 to 2,532) | 1,717 (1,717 to 1,909) |
| v99n-text-staging | 695 (688 to 803) | 668 (627 to 703) | 1,734 (1,727 to 1,951) | not measured |
| v99o-sorts | 5,307 (5,205 to 5,340) | 5,290 (5,288 to 5,329) |  |  |
| v99p-high-cardinality | 817 (685 to 1,179) | 685 (684 to 686) | 2,901 (2,855 to 2,902) | 2,925 (2,924 to 2,925) |
| v99q-customer-stats | 3,562 (3,550 to 3,572) | 3,511 (3,472 to 3,514) |  |  |

What the three runs show:

- Peaks of 3 GB and more repeat closely. The runs of a model on one capacity are within 0 to 4 percent of each other, with three exceptions: v21 on F64 (3,444 to 4,016 MB), v99e on PPU (20,979 to 23,036) and v18 on 10M (2,598 to 3,677 on PPU). F64 and PPU medians agree within 4 percent, except v21, whose F64 median is 15 percent higher.
- Peaks under about 1.5 GB do not. Their three runs typically spread 15 to 70 percent, and a single run can be several times the median: v29 5,967 MB against a median of 766, v24 2,097 against 706, v32 1,459 against 803. In each of these runs the extra memory is Power Query memory (v29: 5,922 of 5,967 MB). It did not repeat on the same model.
- On 10M the same holds: the models whose peak is set by calculated tables or columns repeat within 2 percent (v23, v31, v32, v35, v36, v99p), a plain load spreads 10 to 96 percent (v34 on F64 1,652 to 3,245 MB).
- The earlier single readings that looked like an effect were run to run spread: v33 on PPU read 1,952 MB in the first pass and 554 to 608 MB in three runs now. v00 on 1M read 785 MB on F64 on 2026-11-04 and 615 to 716 MB now.
- Model sizes do not vary. The in-memory size after refresh is the same on F64 and PPU within 1 percent for every model. The `Backup` step gives a different number for some models (v23 on 10M: 1,833 MB on PPU, 1,380 MB in memory), so sizes are only compared on one measure.

So the large effects in this document, several times the baseline, hold over repeated runs on both capacities. A difference of less than about 2 times between two small models is not evidence of a design effect, and neither is a single high reading. The models v24 to v34 on 1M are all within that spread of the baseline.

Gaps: the PPU trace session was lost during some long 10M refreshes, and before the harness handled that, the run was lost with it. v99n on 10M has no run on PPU. One v99f run on F64 has a result but no peak. v99e has two runs on F64 and PPU instead of three.

### 13. The data source changes the peak, not the model

The same models were refreshed from four sources on one capacity, F64-NE (2026-11-20 to 23): the Parquet files with `Binary.Buffer` as in all other findings, the same files without `Binary.Buffer`, the same data as CSV files, and the same tables in a Fabric lakehouse through its SQL endpoint. Median peak in MB and the range, three runs per source unless noted. Parquet has six runs on 1M (three each in two workspaces on the same capacity).

1M:

| Model | Parquet | Parquet without buffer | CSV | SQL | In memory after refresh |
|---|---|---|---|---|---|
| v00-baseline | 862 (617 to 1,025) | 1,704 (1,611 to 1,860) | 376 (373 to 609) | 648 (623 to 949) | 92 to 93 MB |
| v99m-baseline-pq | 800 (701 to 892) | 1,130 (589 to 1,927) | 453 (452 to 794) | 580 (521 to 979) | 136 MB |
| v22-dax-calc-columns | 751 (613 to 816) | 983 (913 to 1,853) |  |  | 133 MB |
| v20-pq-sort | 5,185 (4,610 to 5,281) | 5,191 (5,137 to 5,199) | 7,198 (7,121 to 7,205) | 3,895 (3,890 to 3,960) | 92 MB |
| v99o-sorts | 5,215 (5,206 to 5,377) | 5,226 (5,202 to 5,247) | 7,340 (7,338 to 7,344) | 3,973 (3,960 to 3,987) | 134 MB |
| v21-pq-group-by | 3,466 (3,410 to 3,805) | 3,464 (3,398 to 3,480) | 5,522 (5,517 to 5,524) | 2,761 (2,743 to 2,805) | 119 MB |
| v99q-customer-stats | 3,485 (3,474 to 3,528) | 3,435 (3,420 to 3,458) | 5,564 (5,552 to 5,586) | 2,805 (2,773 to 2,806) | 162 MB |
| v18-pq-10m-summary |  |  |  | 1,436 (587 to 3,633) | 93 MB |
| v99n-text-staging |  |  |  | 545 (467 to 589) | 124 MB |
| v99k-no-buffers |  |  |  | 10,580 (10,447 to 10,620) | 233 MB |
| v19-pq-heavy-10m |  |  |  | failed, Power Query limit |  |

10M:

| Model | Parquet | CSV | SQL | In memory after refresh |
|---|---|---|---|---|
| v00-baseline | 1,714 (1,659 to 1,842) | 1,085 (1,085 to 1,085) | 1,092 (1,090 to 1,092) | 700 to 705 MB |
| v18-pq-10m-summary | 3,487 (3,301 to 3,663) | 1,775 (1,085 to 4,020) | 1,095 (1,095 to 1,952) | 700 to 710 MB |
| v22-dax-calc-columns | 2,231 (1,714 to 2,256) | 1,462 (1,458 to 1,613) | 1,457 (1,455 to 1,477) | 1,030 to 1,038 MB |
| v23-dax-calc-tables | 13,062 (13,062 to 13,063) | 13,064 (13,063 to 13,065) | 13,139 (13,071 to 13,145) | 1,378 to 1,399 MB |
| v21-pq-group-by | failed at 25 GB, 1 run | failed at 25 GB, 1 run | 25,255, 1 run | 954 MB |
| v20-pq-sort | failed at 25 GB, 1 run | failed at 25 GB, 1 run | failed at 25 GB, 1 run |  |
| v99o-sorts | failed at 25 GB, 1 run | failed at 25 GB, 1 run | failed at 25 GB, 1 run |  |
| v99q-customer-stats | failed at 25 GB, 1 run | failed at 25 GB, 1 run | failed at 25 GB, 1 run (see below) |  |

What changes with the source:

- The model does not. The in-memory size after refresh is the same for every source within 1 percent. The model is Import mode, so the data ends up the same.
- Compare F64-NE with F64 only for large peaks. Where the peak is large they agree: v20 from Parquet peaks at 5,185 MB on F64-NE against a median of 5,187 on F64. v00 on 1M peaks at 862 MB (617 to 1,025) on F64-NE against 667 (615 to 716) on F64, a factor of 1.3, which is within the spread between runs on one capacity (finding 12). The lab did not run enough small models on both capacities to tell whether the capacity itself matters.
- A plain load is cheapest from CSV and SQL. v00 on 1M peaks at 376 MB from CSV, 648 from SQL and 862 from Parquet; on 10M at about 1,090 MB from CSV and SQL and 1,714 from Parquet. Parquet without `Binary.Buffer` is the most expensive, 1,704 MB for v00 on 1M. So the buffer around the download lowers the peak of a plain load; it is not what makes the Parquet loads heavy.
- A sort or Group By in Power Query costs 40 to 60 percent more from CSV than from Parquet (v20 7,198 against 5,185 MB, v21 5,522 against 3,466) and 20 to 25 percent less from SQL (3,895 and 2,761). The buffer makes no difference there.
- The SQL source folded little. The query log of the SQL endpoint (`queryinsights.exec_requests_history`, exported to `results/sql-endpoint-query-log.csv` with `analysis/export-sql-query-log.py`; 3,213 statements from 2026-11-20 to 23, 2,992 tied to a harness run) shows which steps reached SQL. v18 sent its whole summary: `select ... sum([Amount]) ..., count(1) ... from [data_10m].[sales] ... group by [StoreKey], [Year]`, 590 rows back. v19 sent part of its steps (`GROUP BY` with `COUNT(DISTINCT`, joins). v20 sent its first sort (`order by [OrderDate] desc, [OrderKey], [LineNumber]`) and not the second, by CustomerKey, which comes after a type change. v21 and v99q sent only plain `SELECT`s of all 2,349,091 Sales rows; v21's adds `datepart("yyyy", [OrderDate])`, so the Year column folded and the Group By did not: its aggregation uses `List.Transform` over `Table.ToRows`, which cannot fold. v99k, v00 and the other models sent plain `SELECT`s only. So v21 and v99q peak 20 percent lower from SQL with nothing folded.
- The pass or fail on F2 follows the peak from each source (finding 9). From Parquet and CSV v20, v21, v99o and v99q fail on F2. From SQL v21 and v99q peak under 3 GB and refreshed on F2; v20, v99o and v99k failed, and v19 failed on the Power Query limit.

Run on 10M, the sort and Group By models do not fit F64 at all (2026-11-22 to 23): v20, v21, v99o and v99q failed at the 25 GB limit from Parquet and from CSV. From SQL v21 refreshed at 25,255 MB, 338 MB under the limit, in one run. v20 and v99o failed from SQL too. The first v99q run from SQL failed after one second at 4,915 MB, which is not a measurement of the model. Run again on 2026-11-23, it failed at the limit after 24 minutes, with a peak of 25,345 MB, 24,188 MB of it Power Query (run `20261123T065902Z-v99q-d3fe`). So of the four, only v21 from SQL fits F64 on 10M. On 1M these models need 3.4 to 5.2 GB, so 10 times the rows needs more than 5 to 7 times the memory.

### 14. Refresh parallelism lowers the peak only when queries overlap

Every run in findings 1 to 13 used `maxParallelism` 6. On 2026-11-23 to 25 four models were refreshed on F64 and PPU at 1, 2 and 6, three runs each (queues `5ac6445b` and `c166545c`), and the full kitchen sink v99 on F64 at 1 and 2 (queue `5a3bb3c9`). F64 medians:

| Model | Parallelism 1 | Parallelism 2 | Parallelism 6 |
|---|---|---|---|
| v99 (the full kitchen sink, Part 1's model) | 11,472 MB, 14 min | 21,078 MB, 11 min | failed at the limit (every earlier run; PPU median 25,952 MB) |
| v99i (buffered Sales staging, three tables reference it) | 13,471 MB, 66 min | 24,175 MB, 37 min | failed at the limit, 24,888 to 24,891 MB (all 3) |
| v99k (sorts, Group By, text staging; no buffers) | 8,561 MB, 5.4 min | 13,188 MB, 9.4 min | 12,954 MB, 9.1 min |
| v20 (two sorts of Sales) | 5,092 MB | 5,122 MB | 5,202 MB |
| v21 (one Group By of Sales) | 3,411 MB | 3,886 MB | 3,456 MB |

- When several heavy queries would run at the same time, lowering parallelism lowers the peak a lot. v99 and v99i, which fail on F64 in every run at the default, refresh at 2 and need less than half the memory at 1. So the kitchen sink model fits F64 without any change to the model; it still needs far more than F2's 3 GB. v99k drops by a third at 1; 2 and 6 are the same, so no more than two of its heavy queries overlap.
- PPU gives the same picture where it has a peak: v99k 8,169 MB at 1 against about 12.9 GB at 2 and 6, v99i 25,855 MB at 6 and about 20.6 GB at 2, v20 and v21 unchanged. The v99i runs at 1 on PPU took about an hour, and the trace session expired before the harness read them.
- When the memory sits in one query, parallelism does nothing. v20 and v21 have one heavy evaluation each; their peaks do not change, and on F2 both failed at parallelism 1 and 2 as at 6 (queue `443bc500`, one run each).
- Every run started with the model loaded from the run before (v99i about 661 MB, v99k about 233 MB as the harness reads them), so these peaks had to fit under the F64 limit minus that model (finding 9). The v99i failures at 6 report a limit of 24,888 to 24,891 MB: 25,600 MB minus the 708 to 711 MB the engine counted as loaded. The v99i runs at 2 refreshed at about 700 MB under that limit. At 6 v99i would fail from an empty model too: its PPU peak at 6 is 25,773 MB (finding 12).
- Duration goes both ways. v99i took 1.8 times as long at 1 as at 2 (66 against 37 minutes; the runs range 58 to 68 and 36 to 44, so they do not overlap). v99k was faster at 1: 5.4 minutes against 9.1 at 6, though its runs at 2 range from 3.5 to 13.7 minutes. Lower parallelism is not simply slower; it depends on whether the queries compete for memory.

- Parallelism also explains part of the run to run spread of small models (finding 12). v24, v29 and v32, each with one high reading in the repeat pass, were refreshed five times at 1 and five times at 6 (queue `cf27e5d0`). At 1 their Power Query peak stayed between 351 and 462 MB in all 15 runs. At 6 it ranged from 271 to 1,304 MB, and the two high readings (v29 1,343 MB, v24 767 MB) were at 6. The median total peak was 10 to 20 percent higher at 1. The largest single reading of the repeat pass, v29 at 5,967 MB, did not come back in 15 runs at 6, so its cause is still open.

So lowering parallelism is a lever for models with several heavy Power Query tables, and no help for a model whose peak is one large step. The lab set it through the enhanced refresh API; 6 is what the service used for the manual refreshes (`docs/harness.md`).

## Where each model refreshes

One row per model and data size. A number is a peak in MB: on F64 and PPU the median of the three runs of the repeat pass (finding 12, 2026-11-19 to 23), where the model has them; otherwise one run, F64 from "All runs" below and PPU from the full pass on 2026-11-16 to 18. "Failed at" is where the engine stopped the refresh. F2 and Pro results are pass or fail; F2 from the first runs and the repeat pass, which ran every 1M model on F2 once, Pro from the full pass. Pro gives no memory figures. "Not tried" on F2 marks v23 on 10M, whose peak is over 13,000 MB, more than four times the F2 limit of about 3,066 MB (finding 9).

| Model | Data | F2 (about 3 GB) | F64 (25 GB) | PPU (100 GB) | Pro |
|---|---|---|---|---|---|
| v00-baseline | 1M | refreshed | refreshed, 667 | refreshed, 604 | refreshed |
| v00-baseline | 10M | refreshed | refreshed, 1,841 | refreshed, 1,841 | refreshed |
| v18-pq-10m-summary | 1M, summary from 10M | refreshed | refreshed, 1,583 | refreshed, 1,920 | refreshed |
| v19-pq-heavy-10m | 1M, analyses on 10M | failed at 3,242 | failed, Power Query limit | failed, Power Query limit, 24,123 | failed, Power Query limit |
| v20-pq-sort | 1M | failed | refreshed, 5,187 | refreshed, 5,105 | refreshed |
| v21-pq-group-by | 1M | failed | refreshed, 3,992 | refreshed, 3,478 | refreshed |
| v22-dax-calc-columns | 1M | refreshed | refreshed, 685 | refreshed, 815 | refreshed |
| v23-dax-calc-tables | 1M | refreshed | refreshed, 1,405 | refreshed, 1,406 | refreshed |
| v23-dax-calc-tables | 10M | not tried, peak far over the F2 limit | refreshed, 13,062 | refreshed, 13,315 | failed, model 1,094 MB over 1 GB |
| v24-bidirectional | 1M | refreshed | refreshed, 706 | refreshed, 677 | refreshed |
| v24a-second-fact | 1M | refreshed | refreshed, 687 | refreshed, 816 | refreshed |
| v24b-second-fact-bidirectional | 1M | refreshed | refreshed, 727 | refreshed, 805 | refreshed |
| v25-many-to-many | 1M | refreshed | refreshed, 902 | refreshed, 939 | refreshed |
| v26-bad-dax | 1M | refreshed | refreshed, 645 | refreshed, 614 | refreshed |
| v27-high-cardinality-visuals | 1M | refreshed | refreshed, 569 | refreshed, 607 | refreshed |
| v28-types-all-text | 1M | refreshed | refreshed, 673 | refreshed, 706 | refreshed |
| v29-keys-as-text | 1M | refreshed | refreshed, 766 | refreshed, 728 | refreshed |
| v30-double-instead-of-fixed | 1M | refreshed | refreshed, 677 | refreshed, 758 | refreshed |
| v31-calc-columns-row | 1M | refreshed | refreshed, 990 | refreshed, 1,001 | refreshed |
| v32-calc-columns-aggregate | 1M | refreshed | refreshed, 803 | refreshed, 850 | refreshed |
| v33-auto-date-time | 1M | refreshed | refreshed, 613 | refreshed, 554 | refreshed |
| v34-auto-date-time-no-date-table | 1M | refreshed | refreshed, 556 | refreshed, 668 | refreshed |
| v35-calc-tables-four-copies | 10M | failed at 3,066 | refreshed, 13,064 | refreshed, 13,320 | failed, model 2,192 MB over 1 GB |
| v36-calc-summary-month-grain | 10M | failed at 3,066 | refreshed, 14,684 | refreshed, 14,934 | failed, model 1,099 MB over 1 GB |
| v99-kitchen-sink | 1M | failed at 3,319 | failed at 25 GB | refreshed, 25,952 | refreshed |
| v99a-no-big-calc-tables | 1M | failed at 3,099 | refreshed, 16,022 | refreshed, 16,117 | refreshed |
| v99b-one-sales-copy | 1M | failed at 3,531 | failed at 25 GB | refreshed, 26,080 | refreshed |
| v99c-crossjoin-only | 1M | failed at 3,293 | failed at 25 GB | refreshed, 26,013 | refreshed |
| v99d-power-query | 1M | failed at 3,363 | refreshed, 16,075 | refreshed, 16,024 | refreshed |
| v99e-sales-flat | 1M | failed at 3,306 | refreshed, 22,850 | refreshed, 22,008 | refreshed |
| v99f-calc-tables | 1M | failed at 3,240 | refreshed, 22,896 | refreshed, 22,841 | refreshed |
| v99g-sales-copy | 1M | failed at 3,101 | refreshed, 22,930 | refreshed, 22,945 | refreshed |
| v99h-staging-buffers | 1M | failed at 3,368 | failed at 25 GB | refreshed, 25,838 | refreshed |
| v99i-buffer-stg-sales | 1M | failed at 3,463 | failed at 25 GB | refreshed, 25,773 | refreshed |
| v99j-buffer-stg-customer | 1M | failed at 3,261 | refreshed, 22,969 | refreshed, 23,111 | refreshed |
| v99k-no-buffers | 1M | failed | refreshed, 13,034 | refreshed, 13,152 | refreshed |
| v99l-no-calc-columns | 1M | failed at 3,146 | refreshed, 12,879 | refreshed, 12,901 | refreshed |
| v99m-baseline-pq | 1M | refreshed | refreshed, 625 | refreshed, 766 | refreshed |
| v99n-text-staging | 1M | refreshed | refreshed, 695 | refreshed, 668 | refreshed |
| v99o-sorts | 1M | failed | refreshed, 5,307 | refreshed, 5,290 | refreshed |
| v99p-high-cardinality | 1M | refreshed | refreshed, 817 | refreshed, 685 | refreshed |
| v99q-customer-stats | 1M | failed | refreshed, 3,562 | refreshed, 3,511 | refreshed |

Read across a row:

- The F2 result follows the peak: every model whose peak is below about 3 GB refreshed on F2, every one above it that was tried failed (finding 9). The PPU peaks sort them the same way.
- F64 fails v19 (Power Query limit) and five v99 models, whose PPU medians are 25,773 to 26,080 MB, just above its 25,593 MB limit. v99i peaked at 23,893 MB on PPU in one early run, so a single peak this close to the limit does not settle the result. At `maxParallelism` 2 or 1, v99 and v99i refresh on F64 (finding 14).
- PPU refreshes everything except v19, which hits the Power Query limit per evaluation that no capacity raises.
- Pro refreshes every 1M model, including all that fail on F2 and F64, and fails the 10M models whose saved model is over 1 GB (finding 11).
- The F64 and PPU medians of a model mostly agree within a few hundred MB. Single runs can differ much more, almost all of it in Power Query: v33 read 1,952 MB on PPU in the full pass and 554 to 608 MB in three runs of the repeat pass; v29 read 5,967 MB once on F64 against a median of 766 (finding 12).

## Diagnostic path, for the narrative

1. v99, a kitchen sink of antipatterns, fails on F2 and F64 and refreshes on Pro.
2. Removing the large calculated tables and the flat table (v99a) brings it to 15.7 GB: refreshes on F64, fails on F2.
3. Adding parts back one by one (v99d to v99j) shows that one `Table.Buffer` on the Sales staging query is what pushes it past 25 GB.
4. Without any `Table.Buffer` (v99k) it still needs 12.7 GB.
5. Splitting v99k: without calculated columns (v99l) still 12.6 GB; with the baseline Power Query (v99m) only 627 MB. The Power Query half is the cause.
6. Adding back one Power Query part at a time to v99m (v99n to v99q): the sorts and the Group By each fail F2, text staging and extra columns do not.
7. The same sort and Group By on the clean baseline (v20, v21) still fail F2.

## Caveats

- The main source cannot fold. With a SQL source, sorts and Group By steps that fold run in the database and do not cost refresh memory. The findings apply to non folding sources (files, web, APIs) and to steps that break folding. Finding 13 measured a SQL source: in this lab most of the heavy steps did not fold even there, and the peaks were 20 to 25 percent lower, not gone.
- The source tests ran on one capacity, F64-NE, and most have three runs per source. Their peaks are not compared with the F64 numbers in the other findings, which come from another capacity.
- Findings 2, 7 and 9 and "Where each model refreshes" give the medians of three runs from the repeat pass (finding 12) where a model has them. Other numbers in findings 1 to 11, such as the PPU trace runs of finding 6 and the error figures, are single measurements, and they say so. Repeated runs can differ a lot. v00 on 1M peaked at 785 MB on 2026-11-04 and at 551 MB on 2026-11-07, with the same rows loaded and the same parallelism; almost all of the difference is Power Query (677 vs 312 MB). v99d, on the other hand, stayed within 1 percent over three runs (16,005 to 16,056 MB). Failed runs vary more, since the peak depends on when the engine stops. Differences of a few hundred MB between single runs are not evidence of a design effect; the large effects in this document (several times the baseline) are well beyond that spread.
- F2 results are pass or fail only.
- Pro results are pass or fail and duration only: one run per model in the first pass, three on 1M and one on 10M in the repeat pass. Pro is shared capacity; its limits are not documented in numbers beyond the 1 GB model size, and they can change.
- The model already in memory does not count in the measured peak. v23 on 10M peaked at 13,064 MB from empty, 13,139 MB with its 1,379 MB model loaded, and 13,062 MB after `clearValues` (F64, 2026-11-12). It counts against the limit instead: the command memory limit is the SKU maximum minus the model size before the refresh.
- The 124 MB customer model was not reproduced exactly. The lab shows the mechanism with models of 72 to 114 MB that need 3.4 to 5.2 GB.
- Peak figures are the engine's approximate peak, not an operating system measurement.

## All runs

Peaks are from F64 unless noted. All sizes are in MB of 1,048,576 bytes.

The same model has a different size depending on where you look:

- Service size: the `Backup` step in the F64 refresh log, the size of the committed model in the service. Measured for every model that refreshed on F64, except v23, v35 and v36 on 10M: their F64 refresh logs have no `Backup` step with a size, so their service size is from the `Backup` step of the PPU trace (1,833, 3,281 and 1,827 MB). It is larger than their in-memory size on F64 (1,379, 2,803 and 1,406 MB).
- Downloaded .pbix: the file size of the model downloaded from the service with its data (REST API Export report, `downloadType=IncludeModel`, 2026-11-11), the size a user sees on disk. The same as refreshing in Desktop and saving: v99 downloaded from Premium Per User is 448.3 MB, and the .pbix saved after the Pro refresh was 447.6 MB (458,321 KB). Only models whose last refresh in that workspace completed with the 1M data (10M for the second v00 row) are listed; a failed refresh leaves a file of about 1 MB.
- In memory after refresh: the VertiPaq size in the service right after a successful refresh, measured by the harness with a DAX query over `INFO.STORAGETABLECOLUMNSEGMENTS` and the column dictionaries (the same storage numbers DAX Studio reads). This is what the capacity holds for the model. Measured from 2026-11-11 on; older runs have no value. The same model reads 10 to 30 % smaller once the service reloads it from storage.
- DAX Studio size: Advanced > View Metrics (VertiPaq Analyzer) in DAX Studio, total size, connected to the model open in Desktop. The in-memory size of the data, dictionaries, hierarchies and relationships.

For v00 on 1M the service size is 73 MB, and a DAX query in the service over `INFO.STORAGETABLECOLUMNSEGMENTS` and the column dictionaries gave 93 MB (harness run on F2, 2026-11-10). The DAX Studio column is filled from DAX Studio connected to the model in Desktop: for v00 on 1M the six tables add up to 97,198,262 bytes, 92.7 MB. Sizes marked (file) are from the .pbix downloaded from F64 (or PPU, where marked) and opened in Desktop without a refresh. A model loaded from a file reads smaller than right after a refresh, mostly in the dictionaries: v00 in the service read 92.7 MB right after a refresh and 66.2 MB once reloaded from storage. So a (file) size compares with the reloaded v00, about 66 MB, not with 92.7 MB.

| Model | What it is | F64 result | F64 peak MB | Power Query MB | F2 result | Service size | In memory after refresh | Downloaded .pbix | DAX Studio size |
|---|---|---|---|---|---|---|---|---|---|
| v00-baseline | clean star schema, 1M | refreshed | 785 | 677 | refreshed | 73 MB | 92.7 MB | 49.2 MB | 92.7 MB |
| v00-baseline | same, 10M | refreshed | 2,040 | 1,832 | refreshed, 26 min | 778 MB | 700 MB | 473.6 MB | 625.7 MB (file) |
| v18-pq-10m-summary | baseline plus a 590 row summary grouped from the 10M file | refreshed | 1,562 | 1,372 | refreshed | 73 MB |  | 49.2 MB |  |
| v19-pq-heavy-10m | baseline plus five Power Query analyses on 10M | failed, Power Query limit (PPU: same error, peak 22,186) | 14,366 to 24,464 at failure |  | failed at 3,242 |  |  |  |  |
| v20-pq-sort | baseline plus two sorts of Sales | refreshed | 5,229 | 4,965 | failed | 72 MB |  | 51.7 MB | 65.3 MB (file) |
| v21-pq-group-by | baseline plus a Group By summary table | refreshed | 3,767 | 3,604 | failed | 85 MB |  | 57.4 MB |  |
| v22-dax-calc-columns | baseline plus 8 calculated columns | refreshed | 686 | 430 | refreshed twice | 101 MB |  | 72.5 MB |  |
| v23-dax-calc-tables | baseline plus 4 calculated tables, 1M | refreshed | 1,405 | 399 | refreshed twice | 184 MB |  | 115.1 MB |  |
| v23-dax-calc-tables | same, 10M | refreshed | 13,062 | 1,202 | not tried, peak far over the F2 limit | 1,833 MB on PPU | 1,379 MB |  |  |
| v35-calc-tables-four-copies | v23 with four copies in Sales Copy, 10M | refreshed | 13,063 | 1,601 | failed at 3,066 | 3,281 MB on PPU | 2,803 MB |  |  |
| v36-calc-summary-month-grain | v23 with Sales Summary by month, 10M | refreshed | 14,759 | 1,194 | failed at 3,066 | 1,827 MB on PPU | 1,406 MB |  |  |
| v24-bidirectional | Sales to Customer filters in both directions | refreshed | 608 | 335 | refreshed | 73 MB |  | 49.2 MB |  |
| v24a-second-fact | baseline plus a second fact table, Orders | refreshed | 933 | 911 | refreshed | 103 MB |  | 66.2 MB |  |
| v24b-second-fact-bidirectional | v24a with Sales to Customer in both directions | refreshed | 1,102 | 1,003 | refreshed | 103 MB |  | 66.2 MB |  |
| v25-many-to-many | baseline plus Customer Segment, many-to-many to Sales | refreshed | 614 | 457 | refreshed | 79 MB | 98.1 MB |  |  |
| v26-bad-dax | five measures in common bad DAX patterns | refreshed | 715 | 689 | refreshed | 73 MB | 92.7 MB on F2 | 49.2 MB |  |
| v27-high-cardinality-visuals | baseline model, report page with high-cardinality visuals | refreshed | 616 | 336 | refreshed | 73 MB |  | 49.2 MB |  |
| v28-types-all-text | almost every column loaded as text | refreshed | 777 | 629 | refreshed | 69 MB | 171.5 MB |  |  |
| v29-keys-as-text | key columns as text | refreshed | 665 to 1,735 (3 runs) | 398 to 1,720 | refreshed | 69 MB | 141.9 MB |  |  |
| v30-double-instead-of-fixed | prices and costs as decimal number instead of fixed decimal | refreshed | 550 | 270 | refreshed | 73 MB | 92.9 MB |  |  |
| v31-calc-columns-row | 32 row-level calculated columns on Sales | refreshed | 913 | 334 | refreshed | 223 MB | 316.8 MB |  | 233.5 MB (file) |
| v32-calc-columns-aggregate | 30 aggregating calculated columns | refreshed | 631 | 595 | refreshed | 221 MB | 367.9 MB |  |  |
| v33-auto-date-time | Auto date/time on, Date table marked | refreshed | 619 | 423 | refreshed | 74 MB | 96.2 MB |  |  |
| v34-auto-date-time-no-date-table | Auto date/time on, Date table not marked | refreshed | 707 | 421 | refreshed | 74 MB | 96.9 MB |  |  |
| v99-kitchen-sink | everything | failed at 25 GB (PPU: refreshed, peak 26,115) |  | 25,958 on PPU | failed at 3,319 | 622 MB on PPU |  | 448.3 MB on PPU (Pro run: 447.6 MB) | 626.4 MB (file, PPU) |
| v99a | v99 without big calculated tables and flat table | refreshed | 16,054 | 15,932 | failed at 3,099 | 185 MB |  | 134.7 MB |  |
| v99b | v99 with one Sales copy and an empty Product Date Grid | failed at 25 GB (PPU: refreshed, peak 25,684) |  | 25,591 on PPU | failed at 3,531 | 517 MB on PPU | 640.6 MB on PPU |  |  |
| v99c | v99 with the Product x Date crossjoin and an empty Sales Copy | failed at 25 GB (PPU: refreshed, peak 25,918) |  | 25,808 on PPU | failed at 3,293 | 358 MB on PPU | 486.6 MB on PPU |  |  |
| v99d | v99a plus an unused heavy query | refreshed | 16,010 | 15,925 | failed at 3,363 | 185 MB |  | 134.7 MB |  |
| v99e | v99d plus the flat table loaded | refreshed | 22,889 | 22,766 | failed at 3,306 | 323 MB |  | 233.4 MB |  |
| v99f | v99e plus three calculated tables | refreshed | 22,752 | 22,600 | failed at 3,240 | 361 MB |  | 248.2 MB |  |
| v99g | v99f plus a copy of Sales | refreshed | 23,025 | 22,899 | failed at 3,101 | 533 MB |  | 376.8 MB |  |
| v99h | v99g plus two staging buffers | failed at 25 GB (PPU: refreshed, peak 25,971) |  | 25,814 on PPU | failed at 3,368 | 534 MB on PPU |  | 376.8 MB on PPU | 540.6 MB (file, PPU) |
| v99i | v99g plus the Sales staging buffer | failed at 25 GB (PPU: refreshed, peak 23,893) |  | 23,700 on PPU | failed at 3,463 | 534 MB on PPU |  | 376.8 MB on PPU | 540.6 MB (file, PPU) |
| v99j | v99g plus the Customer staging buffer | refreshed | 22,894 | 22,789 | failed at 3,261 | 533 MB |  | 376.8 MB | 540.5 MB (file) |
| v99k | v99a without any Table.Buffer | refreshed | 12,992 | 12,892 | failed | 185 MB |  | 134.7 MB |  |
| v99l | v99k without calculated columns | refreshed | 12,878 | 12,760 | failed at 3,146 | 158 MB |  | 112.6 MB |  |
| v99m | v99k with the baseline Power Query | refreshed | 627 | 272 | refreshed | 102 MB |  | 72.7 MB |  |
| v99n | v99m plus text staging | refreshed | 624 | 294 | refreshed | 92 MB |  | 66.7 MB |  |
| v99o | v99m plus sorts | refreshed | 5,337 | 5,048 | failed | 99 MB |  | 74.1 MB |  |
| v99p | v99m plus high cardinality columns | refreshed | 746 | 335 | refreshed | 175 MB |  | 122.2 MB |  |
| v99q | v99m plus the Group By table | refreshed | 3,477 | 3,243 | failed | 114 MB |  | 80.9 MB |  |

## Evidence files

### Monitoring exports (F64 workspace, `SemanticModelLogs`)

Exported from the KQL queryset with the queries in `analysis/refresh-memory.kql`, on 2026-11-06.

| File | Query | Content |
|---|---|---|
| `results/monitoring-refreshes.csv` | 1 | one row per refresh on F64: model, result, peak, Power Query peak, duration, CPU, rows loaded |
| `results/monitoring-peak-latest.csv` | 2 | latest refresh per model, including the 10M runs of v00 and v23 |
| `results/monitoring-peak-latest-before-10m-runs.csv` | 2 | same, before the 10M runs (v00 and v23 on 1M) |
| `results/monitoring-steps-per-table-latest.csv` | 3 | time, CPU and rows per table and step, latest refresh per model (v00 and v23 on 10M) |
| `results/monitoring-steps-per-table-before-10m-runs.csv` | 3 | same, with v00 and v23 on 1M |
| `results/monitoring-failed-steps.csv` | 4 | steps still running when each failed F64 refresh was stopped |

Reading notes: the `Backup` step in the per-table files gives the committed model size in bytes. `ReadData` rows give the rows delivered per partition.

### Screenshots (`docs/screenshots/`)

| File | Shows |
|---|---|
| `f2-v20-pq-sort-resource-governance.png` | v20 on F2: consumed 3,179 MB, limit 3,067 MB, database size before command 4 MB |
| `f2-v99-kitchen-sink-resource-governance.png` | v99 on F2: consumed 3,319 MB, limit 3,065 MB, database size before command 6 MB |
| `f64-v99d-first-version-resource-governance.png` | v99d (first version, with staging buffers) on F64: consumed 25,598 MB, limit 25,593 MB |
| `f64-v99h-staging-buffers-resource-governance.png` | v99h on F64: consumed 25,603 MB, limit 25,592 MB |
| `f64-v99i-buffer-stg-sales-resource-governance.png` | v99i on F64: consumed 25,604 MB, limit 25,592 MB |
| `v19-parameters-last-runs.png` | parameters of v19 for the runs from 09:55 on 2026-11-06 |

### Error texts received as text only

v99l on F2, 2026-11-05 15:06 UTC:

> Data source error Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. [...] More details: consumed memory 3146 MB, memory limit 3066 MB, database size before command execution 5 MB.

v19 on F64, 2026-11-06 10:33:54 UTC (the Power Query limit, finding 8):

> Data source error The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 27004. Used features: (none).

The F2 failures of v99a (3,099 MB, limit 3,065 MB) and v19 (3,242 MB, limit 3,067 MB) were also received as text; their numbers are in the tables above. v20, v21, v99k, v99o and v99q were reported as failed on F2 without the error text.
