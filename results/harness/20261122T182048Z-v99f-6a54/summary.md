# Harness run 20261122T182048Z-v99f-6a54

- Task: refresh
- Variant: v99f-calc-tables
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: b998456d-c044-468d-b9df-2eadae93bd20
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 22,819 MB, Power Query 22,667 MB, duration 23 min, CPU 4,454 s, rows 36,073,405, model 361 MB (Backup step in XMLA trace)
- Refresh request 49e572e0-6c71-4ce0-a050-39367494c71e, 2026-11-22T18:22:03.833 to 2026-11-22T18:45:53.887, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99f-calc-tables on PPU data-1m-v1: failed, peak 73 MB (2026-11-20T17:38:19Z).
  - Peak change: +22,746 MB (+31158.9%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 22,819 MB vs 604 MB (+22,215 MB), Power Query 22,667 MB vs 529 MB, model 361 MB vs 73 MB.
- Model size in memory when the full refresh started: 386 MB. The refresh may use the SKU maximum minus this: 102,014 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,680 MB: OVER (851%); F16 4,734 MB: OVER (482%); F32 9,854 MB: OVER (232%); F64 25,214 MB: fits (91%); PPU 102,014 MB: fits (22%); F2-csv 2,680 MB: OVER (851%); F2-sql 2,680 MB: OVER (851%); F64-NE 25,214 MB: fits (91%); F64-NE-csv 25,214 MB: fits (91%); F64-NE-api 25,214 MB: fits (91%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            78a00a5c-5123-48ef-a449-f334f1e5852f TabularSequencePoint       1399.8     0.3       0
                           Sales Flat.Sales Flat       TabularRefresh       1379.0    74.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1178.7    25.3       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        828.0    25.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        827.7    25.2 2349091
                           Sales Flat.Sales Flat              Process        747.0    74.4       0
                           Sales Flat.Sales Flat             ReadData        746.5    74.4 2349091
                           Sales Flat.Sales Flat           ExecuteSql        631.9     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        350.6     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        331.9     2.4       0
                   Customer Stats.Customer Stats           ExecuteSql        206.7     0.0       0
                   Customer Stats.Customer Stats              Process        125.2     2.4       0
```

## Log

```
2026-11-22T18:21:25Z run 20261122T182048Z-v99f-6a54: variant=v99f-calc-tables data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T18:21:34Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T18:21:41Z PPU: v99f-calc-tables is 78a00a5c-5123-48ef-a449-f334f1e5852f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T18:22:00Z PPU: model size in memory before the refresh: 385.7 MB
2026-11-22T18:22:03Z PPU: trace started (full)
2026-11-22T18:22:03Z PPU: refresh started, request 49e572e0-6c71-4ce0-a050-39367494c71e
2026-11-22T18:46:17Z PPU: refresh refreshed (Completed) 
2026-11-22T18:46:48Z PPU: trace captured 713 events: ProgressReportEnd 666, ExecutionMetrics 36, CommandEnd 11
2026-11-22T18:46:49Z PPU: model size in memory right after the refresh: 491.7 MB
```
