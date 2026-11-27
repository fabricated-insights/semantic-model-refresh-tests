# Harness run 20261122T200824Z-v99i-6a54

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: de7abcdd-2e02-4dd1-9768-3c0bf1e509ff
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 26,051 MB, Power Query 25,862 MB, duration 31 min, CPU 6,198 s, rows 38,422,496, model 534 MB (Backup step in XMLA trace)
- Refresh request 6d5a8c47-a489-4af4-a7ee-4dc882054df0, 2026-11-22T20:09:48.297 to 2026-11-22T20:41:19.307, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on PPU data-1m-v1: failed, peak 14,251 MB (2026-11-20T17:46:45Z).
  - Peak change: +11,800 MB (+82.8%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 26,051 MB vs 604 MB (+25,447 MB), Power Query 25,862 MB vs 529 MB, model 534 MB vs 73 MB.
- Model size in memory when the full refresh started: 541 MB. The refresh may use the SKU maximum minus this: 101,859 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,525 MB: OVER (1032%); F16 4,579 MB: OVER (569%); F32 9,699 MB: OVER (269%); F64 25,059 MB: OVER (104%); PPU 101,859 MB: fits (26%); F2-csv 2,525 MB: OVER (1032%); F2-sql 2,525 MB: OVER (1032%); F64-NE 25,059 MB: OVER (104%); F64-NE-csv 25,059 MB: OVER (104%); F64-NE-api 25,059 MB: OVER (104%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            c22581d6-175d-489e-b120-eb36a486ebd1 TabularSequencePoint       1876.0     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1834.1    91.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1603.1    27.7       0
                           Sales Flat.Sales Flat              Process       1085.5    91.0       0
                           Sales Flat.Sales Flat             ReadData       1084.7    91.0 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1071.9    27.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1071.5    27.6 2349091
                           Sales Flat.Sales Flat           ExecuteSql        748.4     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        591.2     2.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        531.1     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        427.4     0.0       0
                   Customer Stats.Customer Stats              Process        163.7     2.8       0
```

## Log

```
2026-11-22T20:09:05Z run 20261122T200824Z-v99i-6a54: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T20:09:15Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T20:09:23Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T20:09:44Z PPU: model size in memory before the refresh: 540.6 MB
2026-11-22T20:09:48Z PPU: trace started (full)
2026-11-22T20:09:48Z PPU: refresh started, request 6d5a8c47-a489-4af4-a7ee-4dc882054df0
2026-11-22T20:41:33Z PPU: refresh refreshed (Completed) 
2026-11-22T20:42:04Z PPU: trace captured 846 events: ProgressReportEnd 799, ExecutionMetrics 36, CommandEnd 11
2026-11-22T20:42:06Z PPU: model size in memory right after the refresh: 660.7 MB
```
