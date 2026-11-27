# Harness run 20261122T162031Z-v99-6a54

- Task: refresh
- Variant: v99-kitchen-sink
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: 0c79b00a-32a2-4a97-acaf-f2998f498385
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 25,916 MB, Power Query 25,793 MB, duration 29 min, CPU 6,113 s, rows 40,515,912, model 620 MB (Backup step in XMLA trace)
- Refresh request d6f90cd7-e54e-47cd-818f-b01dc20b8ea1, 2026-11-22T16:21:47.957 to 2026-11-22T16:51:02.177, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99-kitchen-sink on PPU data-1m-v1: refreshed, peak 25,952 MB (2026-11-22T11:56:14Z).
  - Peak change: -36 MB (-0.1%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 25,916 MB vs 604 MB (+25,312 MB), Power Query 25,793 MB vs 529 MB, model 620 MB vs 73 MB.
- Model size in memory when the full refresh started: 746 MB. The refresh may use the SKU maximum minus this: 101,654 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,320 MB: OVER (1117%); F16 4,374 MB: OVER (593%); F32 9,494 MB: OVER (273%); F64 24,854 MB: OVER (104%); PPU 101,654 MB: fits (25%); F2-csv 2,320 MB: OVER (1117%); F2-sql 2,320 MB: OVER (1117%); F64-NE 24,854 MB: OVER (104%); F64-NE-csv 24,854 MB: OVER (104%); F64-NE-api 24,854 MB: OVER (104%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            67527e72-ce42-4278-b95a-711034a934b6 TabularSequencePoint       1738.7     0.4       0
                           Sales Flat.Sales Flat       TabularRefresh       1674.9    70.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1592.5    24.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1042.5    24.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1042.2    24.7 2349091
                           Sales Flat.Sales Flat              Process        931.1    69.9       0
                           Sales Flat.Sales Flat             ReadData        930.2    69.9 2349091
                           Sales Flat.Sales Flat           ExecuteSql        743.7     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        549.9     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        545.7     2.5       0
                   Customer Stats.Customer Stats           ExecuteSql        335.9     0.0       0
                   Customer Stats.Customer Stats              Process        209.6     2.5       0
```

## Log

```
2026-11-22T16:21:16Z run 20261122T162031Z-v99-6a54: variant=v99-kitchen-sink data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T16:21:24Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T16:21:26Z PPU: v99-kitchen-sink is 67527e72-ce42-4278-b95a-711034a934b6, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T16:21:44Z PPU: model size in memory before the refresh: 746.5 MB
2026-11-22T16:21:47Z PPU: trace started (full)
2026-11-22T16:21:48Z PPU: refresh started, request d6f90cd7-e54e-47cd-818f-b01dc20b8ea1
2026-11-22T16:51:32Z PPU: refresh refreshed (Completed) 
2026-11-22T16:52:03Z PPU: trace captured 746 events: ProgressReportEnd 725, ExecutionMetrics 11, CommandEnd 10
2026-11-22T16:52:05Z PPU: model size in memory right after the refresh: 744.1 MB
```
