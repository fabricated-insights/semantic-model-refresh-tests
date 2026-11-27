# Harness run 20261124T190819Z-v20-c166

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 09956b53-421c-45e7-8f7a-ab4a9a01c857
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 5,164 MB, Power Query 4,919 MB, duration 5 min, CPU 339 s, rows 2,561,140, model 72 MB (Backup step in XMLA trace)
- Refresh request b3fa01de-6540-40f3-b092-2e31d8c06480, 2026-11-24T19:11:12.27 to 2026-11-24T19:15:57.127, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v20-pq-sort on PPU data-1m-v1: refreshed, peak 5,156 MB (2026-11-20T13:56:33Z).
  - Peak change: +8 MB (+0.2%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 5,164 MB vs 604 MB (+4,560 MB), Power Query 4,919 MB vs 529 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 102,308 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (174%); F16 5,028 MB: OVER (103%); F32 10,148 MB: fits (51%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (174%); F2-sql 2,974 MB: OVER (174%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  6507a4e8-9e64-476c-92dd-186299e9d72f TabularSequencePoint        277.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        274.6    18.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        174.7    18.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        174.5    18.4 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         99.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.4     8.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.3     7.2       0
                                                  <NA>               Commit          5.3     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.6     1.6       0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          2.6     0.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.5     1.5       0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b           ExecuteSql          2.4     0.0       0
```

## Log

```
2026-11-24T19:10:29Z run 20261124T190819Z-v20-c166: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T19:10:37Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T19:10:39Z PPU: v20-pq-sort is 6507a4e8-9e64-476c-92dd-186299e9d72f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T19:11:08Z PPU: model size in memory before the refresh: 91.9 MB
2026-11-24T19:11:12Z PPU: trace started (full)
2026-11-24T19:11:12Z PPU: refresh started, request b3fa01de-6540-40f3-b092-2e31d8c06480
2026-11-24T19:16:23Z PPU: refresh refreshed (Completed) 
2026-11-24T19:16:54Z PPU: trace captured 255 events: ProgressReportEnd 236, CommandEnd 10, ExecutionMetrics 9
2026-11-24T19:16:55Z PPU: model size in memory right after the refresh: 91.9 MB
```
