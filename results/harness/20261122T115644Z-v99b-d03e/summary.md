# Harness run 20261122T115644Z-v99b-d03e

- Task: refresh
- Variant: v99b-one-sales-copy
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"}
- Notebook run: 34d24e00-4102-4227-84bd-437f224873bc
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 25,840 MB, Power Query 25,756 MB, duration 25 min, CPU 5,320 s, rows 28,053,515, model 519 MB (Backup step in XMLA trace)
- Refresh request 0466b992-ecf1-442f-a734-877a3a578832, 2026-11-22T11:57:57.197 to 2026-11-22T12:23:37.687, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99b-one-sales-copy on PPU data-1m-v1: failed, peak 14,741 MB (2026-11-20T16:53:14Z).
  - Peak change: +11,099 MB (+75.3%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 25,840 MB vs 604 MB (+25,236 MB), Power Query 25,756 MB vs 529 MB, model 519 MB vs 73 MB.
- Model size in memory when the full refresh started: 522 MB. The refresh may use the SKU maximum minus this: 101,878 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,544 MB: OVER (1016%); F16 4,598 MB: OVER (562%); F32 9,718 MB: OVER (266%); F64 25,078 MB: OVER (103%); PPU 101,878 MB: fits (25%); F2-csv 2,544 MB: OVER (1016%); F2-sql 2,544 MB: OVER (1016%); F64-NE 25,078 MB: OVER (103%); F64-NE-csv 25,078 MB: OVER (103%); F64-NE-api 25,078 MB: OVER (103%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            03d0c1da-34b0-4aba-85d6-ed2d23257e66 TabularSequencePoint       1525.2     0.4       0
                           Sales Flat.Sales Flat       TabularRefresh       1480.9    68.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1476.3    24.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        906.5    24.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        906.2    24.7 2349091
                           Sales Flat.Sales Flat           ExecuteSql        890.9     0.0       0
                           Sales Flat.Sales Flat              Process        589.8    68.4       0
                           Sales Flat.Sales Flat             ReadData        589.2    68.3 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        569.7     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        526.3     2.8       0
                   Customer Stats.Customer Stats           ExecuteSql        276.0     0.0       0
                   Customer Stats.Customer Stats              Process        250.2     2.8       0
```

## Log

```
2026-11-22T11:57:17Z run 20261122T115644Z-v99b-d03e: variant=v99b-one-sales-copy data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"} pipeline_run=d03ebe4c-5e34-468a-95cc-210073f03fa3
2026-11-22T11:57:29Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3f3664b0c9f3f69adfe71227615b57f4f9e5871a has no changes for its items; no update needed
2026-11-22T11:57:36Z PPU: v99b-one-sales-copy is 03d0c1da-34b0-4aba-85d6-ed2d23257e66, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T11:57:53Z PPU: model size in memory before the refresh: 521.5 MB
2026-11-22T11:57:57Z PPU: trace started (full)
2026-11-22T11:57:57Z PPU: refresh started, request 0466b992-ecf1-442f-a734-877a3a578832
2026-11-22T12:23:41Z PPU: refresh refreshed (Completed) 
2026-11-22T12:24:11Z PPU: trace captured 662 events: ProgressReportEnd 615, ExecutionMetrics 36, CommandEnd 11
2026-11-22T12:24:13Z PPU: model size in memory right after the refresh: 642.6 MB
```
