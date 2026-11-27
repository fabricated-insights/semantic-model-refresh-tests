# Harness run 20261125T075251Z-v20-c166

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 5829ea86-5172-415f-9803-7fe8f18a9095
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 5,207 MB, Power Query 4,968 MB, duration 3 min, CPU 224 s, rows 2,561,140, model 72 MB (Backup step in XMLA trace)
- Refresh request 3d7a69a1-e205-4439-a6df-a0266dc83e6f, 2026-11-25T07:56:09.44 to 2026-11-25T07:59:31.153, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v20-pq-sort on PPU data-1m-v1: refreshed, peak 5,247 MB (2026-11-25T01:49:53Z).
  - Peak change: -40 MB (-0.8%).
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 102,335 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (174%); F16 5,055 MB: OVER (103%); F32 10,175 MB: fits (51%); F64 25,535 MB: fits (20%); PPU 102,335 MB: fits (5%); F2-csv 3,001 MB: OVER (174%); F2-sql 3,001 MB: OVER (174%); F64-NE 25,535 MB: fits (20%); F64-NE-csv 25,535 MB: fits (20%); F64-NE-api 25,535 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  6507a4e8-9e64-476c-92dd-186299e9d72f TabularSequencePoint        196.3     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        185.1    16.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        100.1    16.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         99.8    16.5 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         84.9     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.5     6.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.3     5.3       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.5     1.7       0
                                                  <NA>               Commit          3.9     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.4     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.2     1.6  104990
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql          2.0     0.0       0
```

## Log

```
2026-11-25T07:55:24Z run 20261125T075251Z-v20-c166: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T07:55:31Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T07:55:34Z PPU: v20-pq-sort is 6507a4e8-9e64-476c-92dd-186299e9d72f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T07:56:05Z PPU: model size in memory before the refresh: 65.3 MB
2026-11-25T07:56:09Z PPU: trace started (full)
2026-11-25T07:56:09Z PPU: refresh started, request 3d7a69a1-e205-4439-a6df-a0266dc83e6f
2026-11-25T07:59:50Z PPU: refresh refreshed (Completed) 
2026-11-25T08:00:21Z PPU: trace captured 256 events: ProgressReportEnd 236, ExecutionMetrics 10, CommandEnd 10
2026-11-25T08:00:21Z PPU: model size in memory right after the refresh: 91.9 MB
```
