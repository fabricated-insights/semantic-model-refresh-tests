# Harness run 20261122T204244Z-v99j-6a54

- Task: refresh
- Variant: v99j-buffer-stg-customer
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: 760ea81e-72db-4e51-9c2b-fff7dade3a53
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 23,282 MB, Power Query 23,130 MB, duration 23 min, CPU 4,536 s, rows 38,422,496, model 534 MB (Backup step in XMLA trace)
- Refresh request b5eec584-a7ed-436d-b284-063ca88acfb3, 2026-11-22T20:43:57.337 to 2026-11-22T21:06:55.367, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99j-buffer-stg-customer on PPU data-1m-v1: failed, peak 193 MB (2026-11-20T17:49:00Z).
  - Peak change: +23,089 MB (+11963.2%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 23,282 MB vs 604 MB (+22,678 MB), Power Query 23,130 MB vs 529 MB, model 534 MB vs 73 MB.
- Model size in memory when the full refresh started: 543 MB. The refresh may use the SKU maximum minus this: 101,857 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,523 MB: OVER (923%); F16 4,577 MB: OVER (509%); F32 9,697 MB: OVER (240%); F64 25,057 MB: fits (93%); PPU 101,857 MB: fits (23%); F2-csv 2,523 MB: OVER (923%); F2-sql 2,523 MB: OVER (923%); F64-NE 25,057 MB: fits (93%); F64-NE-csv 25,057 MB: fits (93%); F64-NE-api 25,057 MB: fits (93%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            69bc2532-0803-4ff1-841a-d6893208f449 TabularSequencePoint       1363.1     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1257.4    82.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1184.8    27.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        821.0    26.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        820.6    26.9 2349091
                           Sales Flat.Sales Flat              Process        732.1    82.1       0
                           Sales Flat.Sales Flat             ReadData        731.3    82.1 2349091
                           Sales Flat.Sales Flat           ExecuteSql        525.2     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        387.1     2.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        363.8     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        243.4     0.0       0
                   Customer Stats.Customer Stats              Process        143.6     2.8       0
```

## Log

```
2026-11-22T20:43:18Z run 20261122T204244Z-v99j-6a54: variant=v99j-buffer-stg-customer data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T20:43:26Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T20:43:35Z PPU: v99j-buffer-stg-customer is 69bc2532-0803-4ff1-841a-d6893208f449, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T20:43:53Z PPU: model size in memory before the refresh: 542.7 MB
2026-11-22T20:43:57Z PPU: trace started (full)
2026-11-22T20:43:57Z PPU: refresh started, request b5eec584-a7ed-436d-b284-063ca88acfb3
2026-11-22T21:07:10Z PPU: refresh refreshed (Completed) 
2026-11-22T21:07:41Z PPU: trace captured 846 events: ProgressReportEnd 799, ExecutionMetrics 36, CommandEnd 11
2026-11-22T21:07:43Z PPU: model size in memory right after the refresh: 660.7 MB
```
