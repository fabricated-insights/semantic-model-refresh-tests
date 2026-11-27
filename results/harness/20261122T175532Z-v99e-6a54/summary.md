# Harness run 20261122T175532Z-v99e-6a54

- Task: refresh
- Variant: v99e-sales-flat
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: 81b1c162-0be4-4a5c-bbfe-e6e0e856138c
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 20,979 MB, Power Query 20,890 MB, duration 22 min, CPU 3,668 s, rows 24,459,705, model 323 MB (Backup step in XMLA trace)
- Refresh request caa3a740-7005-471c-907e-2c8a43b2e5d2, 2026-11-22T17:56:43.503 to 2026-11-22T18:19:26.987, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99e-sales-flat on PPU data-1m-v1: refreshed, peak 22,798 MB (2026-11-22T13:35:22Z).
  - Peak change: -1,819 MB (-8.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 20,979 MB vs 604 MB (+20,375 MB), Power Query 20,890 MB vs 529 MB, model 323 MB vs 73 MB.
- Model size in memory when the full refresh started: 357 MB. The refresh may use the SKU maximum minus this: 102,043 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,709 MB: OVER (774%); F16 4,763 MB: OVER (440%); F32 9,883 MB: OVER (212%); F64 25,243 MB: fits (83%); PPU 102,043 MB: fits (21%); F2-csv 2,709 MB: OVER (774%); F2-sql 2,709 MB: OVER (774%); F64-NE 25,243 MB: fits (83%); F64-NE-csv 25,243 MB: fits (83%); F64-NE-api 25,243 MB: fits (83%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            a580ec47-fa81-43a8-98d8-f79d00b354d1 TabularSequencePoint       1344.0     0.3       0
                           Sales Flat.Sales Flat       TabularRefresh       1327.9    73.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1318.6    23.8       0
                           Sales Flat.Sales Flat           ExecuteSql       1134.3     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        989.6     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        879.2     3.3       0
                   Customer Stats.Customer Stats              Process        500.2     3.2       0
                   Customer Stats.Customer Stats             ReadData        499.5     2.7  471482
                   Customer Stats.Customer Stats           ExecuteSql        378.9     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        328.9    23.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        328.7    23.8 2349091
                           Sales Flat.Sales Flat              Process        193.5    73.1       0
```

## Log

```
2026-11-22T17:56:05Z run 20261122T175532Z-v99e-6a54: variant=v99e-sales-flat data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T17:56:16Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T17:56:22Z PPU: v99e-sales-flat is a580ec47-fa81-43a8-98d8-f79d00b354d1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T17:56:40Z PPU: model size in memory before the refresh: 356.6 MB
2026-11-22T17:56:43Z PPU: trace started (full)
2026-11-22T17:56:43Z PPU: refresh started, request caa3a740-7005-471c-907e-2c8a43b2e5d2
2026-11-22T18:19:27Z PPU: refresh refreshed (Completed) 
2026-11-22T18:19:58Z PPU: trace captured 625 events: ProgressReportEnd 604, ExecutionMetrics 11, CommandEnd 10
2026-11-22T18:19:59Z PPU: model size in memory right after the refresh: 459.7 MB
```
