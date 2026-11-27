# Harness run 20261124T185245Z-v20-c166

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 73068b5c-d89a-4d1b-80ba-5c5e8680bdd7
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 5,177 MB, Power Query 4,972 MB, duration 4 min, CPU 243 s, rows 2,561,140, model 72 MB (Backup step in XMLA trace)
- Refresh request 5affc3dc-5877-490c-896f-8604e7bf52ff, 2026-11-24T18:53:53.703 to 2026-11-24T18:57:34.86, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v20-pq-sort on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 646 MB. The refresh may use the SKU maximum minus this: 101,754 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,420 MB: OVER (214%); F16 4,474 MB: OVER (116%); F32 9,594 MB: fits (54%); F64 24,954 MB: fits (21%); PPU 101,754 MB: fits (5%); F2-csv 2,420 MB: OVER (214%); F2-sql 2,420 MB: OVER (214%); F64-NE 24,954 MB: fits (21%); F64-NE-csv 24,954 MB: fits (21%); F64-NE-api 24,954 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  6507a4e8-9e64-476c-92dd-186299e9d72f TabularSequencePoint        214.8     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        205.2    19.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        110.0    19.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        109.6    19.3 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         95.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.4     8.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.3     7.0       0
                                                  <NA>               Commit          4.8     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.7     1.5       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.3     1.5       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.2     1.5  104990
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          1.1     0.1       0
```

## Log

```
2026-11-24T18:53:23Z run 20261124T185245Z-v20-c166: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T18:53:29Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T18:53:30Z PPU: v20-pq-sort is 6507a4e8-9e64-476c-92dd-186299e9d72f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T18:53:50Z PPU: model size in memory before the refresh: 645.6 MB
2026-11-24T18:53:53Z PPU: trace started (full)
2026-11-24T18:53:53Z PPU: refresh started, request 5affc3dc-5877-490c-896f-8604e7bf52ff
2026-11-24T18:58:04Z PPU: refresh refreshed (Completed) 
2026-11-24T18:58:35Z PPU: trace captured 271 events: ProgressReportEnd 237, ExecutionMetrics 23, CommandEnd 11
2026-11-24T18:58:36Z PPU: model size in memory right after the refresh: 91.9 MB
```
