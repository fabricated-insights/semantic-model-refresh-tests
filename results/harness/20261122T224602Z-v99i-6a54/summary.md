# Harness run 20261122T224602Z-v99i-6a54

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: eb19f141-a1be-42ba-a2eb-f1bdb7c1fbaf
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 25,740 MB, Power Query 25,600 MB, duration 21 min, CPU 4,252 s, rows 38,422,496, model 534 MB (Backup step in XMLA trace)
- Refresh request b819e64f-8e4c-46f6-aaa9-58c5126034ac, 2026-11-22T22:49:11.957 to 2026-11-22T23:10:39.06, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on PPU data-1m-v1: refreshed, peak 26,051 MB (2026-11-22T20:42:04Z).
  - Peak change: -311 MB (-1.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 25,740 MB vs 604 MB (+25,136 MB), Power Query 25,600 MB vs 529 MB, model 534 MB vs 73 MB.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 101,739 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (1070%); F16 4,459 MB: OVER (577%); F32 9,579 MB: OVER (269%); F64 24,939 MB: OVER (103%); PPU 101,739 MB: fits (25%); F2-csv 2,405 MB: OVER (1070%); F2-sql 2,405 MB: OVER (1070%); F64-NE 24,939 MB: OVER (103%); F64-NE-csv 24,939 MB: OVER (103%); F64-NE-api 24,939 MB: OVER (103%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            c22581d6-175d-489e-b120-eb36a486ebd1 TabularSequencePoint       1271.3     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1225.0    82.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1119.7    27.0       0
                           Sales Flat.Sales Flat              Process        737.8    82.5       0
                           Sales Flat.Sales Flat             ReadData        737.1    82.5 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        726.2    26.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        725.9    26.9 2349091
                           Sales Flat.Sales Flat           ExecuteSql        487.1     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        395.7     2.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        393.4     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        298.0     0.0       0
                   Customer Stats.Customer Stats              Process         97.6     2.5       0
```

## Log

```
2026-11-22T22:48:29Z run 20261122T224602Z-v99i-6a54: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T22:48:39Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T22:48:40Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T22:49:08Z PPU: model size in memory before the refresh: 660.7 MB
2026-11-22T22:49:11Z PPU: trace started (full)
2026-11-22T22:49:12Z PPU: refresh started, request b819e64f-8e4c-46f6-aaa9-58c5126034ac
2026-11-22T23:10:55Z PPU: refresh refreshed (Completed) 
2026-11-22T23:11:26Z PPU: trace captured 819 events: ProgressReportEnd 798, ExecutionMetrics 11, CommandEnd 10
2026-11-22T23:11:27Z PPU: model size in memory right after the refresh: 660.7 MB
```
