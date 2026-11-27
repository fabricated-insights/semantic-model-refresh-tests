# Harness run 20261122T122500Z-v99c-d03e

- Task: refresh
- Variant: v99c-crossjoin-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"}
- Notebook run: 8d180939-4c49-4874-bc47-26c33a495ce6
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 26,013 MB, Power Query 25,881 MB, duration 26 min, CPU 5,492 s, rows 35,817,730, model 358 MB (Backup step in XMLA trace)
- Refresh request a1fc5aad-8c08-421d-afdd-c083630b2dc3, 2026-11-22T12:28:02.03 to 2026-11-22T12:54:01.717, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99c-crossjoin-only on PPU data-1m-v1: failed, peak 14,323 MB (2026-11-20T16:56:33Z).
  - Peak change: +11,690 MB (+81.6%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 26,013 MB vs 604 MB (+25,409 MB), Power Query 25,881 MB vs 529 MB, model 358 MB vs 73 MB.
- Model size in memory when the full refresh started: 380 MB. The refresh may use the SKU maximum minus this: 102,020 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,686 MB: OVER (969%); F16 4,740 MB: OVER (549%); F32 9,860 MB: OVER (264%); F64 25,220 MB: OVER (103%); PPU 102,020 MB: fits (25%); F2-csv 2,686 MB: OVER (969%); F2-sql 2,686 MB: OVER (969%); F64-NE 25,220 MB: OVER (103%); F64-NE-csv 25,220 MB: OVER (103%); F64-NE-api 25,220 MB: OVER (103%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            364f4109-e09b-4cda-a773-d642978613b4 TabularSequencePoint       1530.2     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1511.1    83.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1476.7    28.1       0
                           Sales Flat.Sales Flat           ExecuteSql        871.4     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        853.3    28.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        852.9    28.0 2349091
                           Sales Flat.Sales Flat              Process        639.6    83.9       0
                           Sales Flat.Sales Flat             ReadData        638.9    83.9 2349091
                   Customer Stats.Customer Stats       TabularRefresh        633.8     3.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        623.3     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        409.5     0.0       0
                   Customer Stats.Customer Stats              Process        224.2     2.9       0
```

## Log

```
2026-11-22T12:27:16Z run 20261122T122500Z-v99c-d03e: variant=v99c-crossjoin-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"} pipeline_run=d03ebe4c-5e34-468a-95cc-210073f03fa3
2026-11-22T12:27:27Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3f3664b0c9f3f69adfe71227615b57f4f9e5871a has no changes for its items; no update needed
2026-11-22T12:27:34Z PPU: v99c-crossjoin-only is 364f4109-e09b-4cda-a773-d642978613b4, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T12:27:58Z PPU: model size in memory before the refresh: 380.4 MB
2026-11-22T12:28:01Z PPU: trace started (full)
2026-11-22T12:28:02Z PPU: refresh started, request a1fc5aad-8c08-421d-afdd-c083630b2dc3
2026-11-22T12:54:16Z PPU: refresh refreshed (Completed) 
2026-11-22T12:54:47Z PPU: trace captured 640 events: ProgressReportEnd 593, ExecutionMetrics 36, CommandEnd 11
2026-11-22T12:54:48Z PPU: model size in memory right after the refresh: 486.6 MB
```
