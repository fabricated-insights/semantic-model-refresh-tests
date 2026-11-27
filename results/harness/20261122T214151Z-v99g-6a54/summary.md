# Harness run 20261122T214151Z-v99g-6a54

- Task: refresh
- Variant: v99g-sales-copy
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: b883a604-71fd-41c8-9eb3-01bd6e7a21b2
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 23,123 MB, Power Query 23,000 MB, duration 37 min, CPU 7,667 s, rows 38,422,496, model 536 MB (Backup step in XMLA trace)
- Refresh request ef2866b8-660c-43d4-82fb-5c3dde0ea06c, 2026-11-22T21:42:56.873 to 2026-11-22T22:19:52.233, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99g-sales-copy on PPU data-1m-v1: refreshed, peak 22,918 MB (2026-11-22T19:29:40Z).
  - Peak change: +205 MB (+0.9%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 23,123 MB vs 604 MB (+22,519 MB), Power Query 23,000 MB vs 529 MB, model 536 MB vs 73 MB.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 101,737 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,403 MB: OVER (962%); F16 4,457 MB: OVER (519%); F32 9,577 MB: OVER (241%); F64 24,937 MB: fits (93%); PPU 101,737 MB: fits (23%); F2-csv 2,403 MB: OVER (962%); F2-sql 2,403 MB: OVER (962%); F64-NE 24,937 MB: fits (93%); F64-NE-csv 24,937 MB: fits (93%); F64-NE-api 24,937 MB: fits (93%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            0fc043ea-05ca-437e-b339-49dc7a786423 TabularSequencePoint       2204.0     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       2151.1    77.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       2025.7    25.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1238.3    25.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1237.9    25.4 2349091
                           Sales Flat.Sales Flat              Process       1113.5    77.3       0
                           Sales Flat.Sales Flat             ReadData       1112.8    77.3 2349091
                           Sales Flat.Sales Flat           ExecuteSql       1037.4     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        787.2     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        602.1     2.8       0
                   Customer Stats.Customer Stats           ExecuteSql        354.4     0.0       0
                   Customer Stats.Customer Stats              Process        247.5     2.7       0
```

## Log

```
2026-11-22T21:42:25Z run 20261122T214151Z-v99g-6a54: variant=v99g-sales-copy data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T21:42:35Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T21:42:36Z PPU: v99g-sales-copy is 0fc043ea-05ca-437e-b339-49dc7a786423, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T21:42:53Z PPU: model size in memory before the refresh: 662.8 MB
2026-11-22T21:42:56Z PPU: trace started (full)
2026-11-22T21:42:57Z PPU: refresh started, request ef2866b8-660c-43d4-82fb-5c3dde0ea06c
2026-11-22T22:20:12Z PPU: refresh refreshed (Completed) 
2026-11-22T22:20:43Z PPU: trace captured 819 events: ProgressReportEnd 798, ExecutionMetrics 11, CommandEnd 10
2026-11-22T22:20:45Z PPU: model size in memory right after the refresh: 662.8 MB
```
