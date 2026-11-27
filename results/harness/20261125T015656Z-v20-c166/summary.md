# Harness run 20261125T015656Z-v20-c166

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: e5739153-9331-4212-81c3-17e1c9dc7816
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 5,215 MB, Power Query 4,962 MB, duration 6 min, CPU 469 s, rows 2,561,140, model 72 MB (Backup step in XMLA trace)
- Refresh request 7b291ea8-dfe2-433c-9751-9cb355824638, 2026-11-25T01:58:08.643 to 2026-11-25T02:04:17.76, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v20-pq-sort on PPU data-1m-v1: refreshed, peak 5,164 MB (2026-11-24T19:16:54Z).
  - Peak change: +51 MB (+1.0%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 5,215 MB vs 604 MB (+4,611 MB), Power Query 4,962 MB vs 529 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 102,308 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (175%); F16 5,028 MB: OVER (104%); F32 10,148 MB: fits (51%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (175%); F2-sql 2,974 MB: OVER (175%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  6507a4e8-9e64-476c-92dd-186299e9d72f TabularSequencePoint        358.6     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        353.2    20.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        240.8    20.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        240.5    20.0 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        112.3     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.6     8.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.4     7.4       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.0     1.9       0
                                                  <NA>               Commit          5.0     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.8     1.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.7     1.8  104990
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          2.2     0.1       0
```

## Log

```
2026-11-25T01:57:36Z run 20261125T015656Z-v20-c166: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T01:57:42Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T01:57:44Z PPU: v20-pq-sort is 6507a4e8-9e64-476c-92dd-186299e9d72f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T01:58:05Z PPU: model size in memory before the refresh: 91.9 MB
2026-11-25T01:58:08Z PPU: trace started (full)
2026-11-25T01:58:08Z PPU: refresh started, request 7b291ea8-dfe2-433c-9751-9cb355824638
2026-11-25T02:04:20Z PPU: refresh refreshed (Completed) 
2026-11-25T02:04:50Z PPU: trace captured 254 events: ProgressReportEnd 236, CommandEnd 10, ExecutionMetrics 8
2026-11-25T02:04:51Z PPU: model size in memory right after the refresh: 91.9 MB
```
