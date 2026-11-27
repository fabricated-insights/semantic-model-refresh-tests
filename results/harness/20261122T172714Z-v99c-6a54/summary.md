# Harness run 20261122T172714Z-v99c-6a54

- Task: refresh
- Variant: v99c-crossjoin-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: fc80585f-d72e-40f3-be2d-9cc69998a8ad
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 25,787 MB, Power Query 25,681 MB, duration 24 min, CPU 5,041 s, rows 35,817,730, model 358 MB (Backup step in XMLA trace)
- Refresh request 48dc9f31-50b6-44c7-9120-fa4baf1e48a2, 2026-11-22T17:30:18.203 to 2026-11-22T17:54:15.853, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99c-crossjoin-only on PPU data-1m-v1: refreshed, peak 26,013 MB (2026-11-22T12:54:47Z).
  - Peak change: -226 MB (-0.9%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 25,787 MB vs 604 MB (+25,183 MB), Power Query 25,681 MB vs 529 MB, model 358 MB vs 73 MB.
- Model size in memory when the full refresh started: 380 MB. The refresh may use the SKU maximum minus this: 102,020 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,686 MB: OVER (960%); F16 4,740 MB: OVER (544%); F32 9,860 MB: OVER (262%); F64 25,220 MB: OVER (102%); PPU 102,020 MB: fits (25%); F2-csv 2,686 MB: OVER (960%); F2-sql 2,686 MB: OVER (960%); F64-NE 25,220 MB: OVER (102%); F64-NE-csv 25,220 MB: OVER (102%); F64-NE-api 25,220 MB: OVER (102%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            364f4109-e09b-4cda-a773-d642978613b4 TabularSequencePoint       1415.2     0.4       0
                           Sales Flat.Sales Flat       TabularRefresh       1396.1    76.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1366.9    25.8       0
                           Sales Flat.Sales Flat           ExecuteSql       1046.5     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        685.7    25.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        685.4    25.8 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        681.1     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        648.6     2.9       0
                   Customer Stats.Customer Stats           ExecuteSql        391.2     0.0       0
                           Sales Flat.Sales Flat              Process        349.6    76.2       0
                           Sales Flat.Sales Flat             ReadData        349.0    76.1 2349091
                   Customer Stats.Customer Stats              Process        257.3     2.9       0
```

## Log

```
2026-11-22T17:29:30Z run 20261122T172714Z-v99c-6a54: variant=v99c-crossjoin-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T17:29:43Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T17:29:50Z PPU: v99c-crossjoin-only is 364f4109-e09b-4cda-a773-d642978613b4, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T17:30:14Z PPU: model size in memory before the refresh: 380.4 MB
2026-11-22T17:30:18Z PPU: trace started (full)
2026-11-22T17:30:18Z PPU: refresh started, request 48dc9f31-50b6-44c7-9120-fa4baf1e48a2
2026-11-22T17:54:32Z PPU: refresh refreshed (Completed) 
2026-11-22T17:55:03Z PPU: trace captured 613 events: ProgressReportEnd 592, ExecutionMetrics 11, CommandEnd 10
2026-11-22T17:55:04Z PPU: model size in memory right after the refresh: 486.6 MB
```
