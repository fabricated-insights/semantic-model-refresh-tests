# Harness run 20261125T080108Z-v20-c166

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 27f8c560-641d-46d7-ac4e-c8c877786b79
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 5,234 MB, Power Query 4,972 MB, duration 13 min, CPU 1,122 s, rows 2,561,140, model 72 MB (Backup step in XMLA trace)
- Refresh request ed7d858c-d1b8-463d-98a0-70f738a4717f, 2026-11-25T08:04:37.127 to 2026-11-25T08:17:21.593, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v20-pq-sort on PPU data-1m-v1: refreshed, peak 5,122 MB (2026-11-25T01:56:26Z).
  - Peak change: +112 MB (+2.2%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 102,308 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (176%); F16 5,028 MB: OVER (104%); F32 10,148 MB: fits (52%); F64 25,508 MB: fits (21%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (176%); F2-sql 2,974 MB: OVER (176%); F64-NE 25,508 MB: fits (21%); F64-NE-csv 25,508 MB: fits (21%); F64-NE-api 25,508 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    6507a4e8-9e64-476c-92dd-186299e9d72f TabularSequencePoint        758.8     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        718.2    20.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        497.1    20.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        496.9    20.7 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        221.0     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.8     7.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.6     5.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.6     2.1       0
                                                                    <NA>               Commit          3.8     0.0    <NA>
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.0     2.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.8     2.0  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.2     0.6       0
```

## Log

```
2026-11-25T08:03:49Z run 20261125T080108Z-v20-c166: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T08:03:58Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T08:03:59Z PPU: v20-pq-sort is 6507a4e8-9e64-476c-92dd-186299e9d72f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T08:04:33Z PPU: model size in memory before the refresh: 91.9 MB
2026-11-25T08:04:36Z PPU: trace started (full)
2026-11-25T08:04:37Z PPU: refresh started, request ed7d858c-d1b8-463d-98a0-70f738a4717f
2026-11-25T08:17:49Z PPU: refresh refreshed (Completed) 
2026-11-25T08:18:20Z PPU: trace captured 255 events: ProgressReportEnd 236, CommandEnd 10, ExecutionMetrics 9
2026-11-25T08:18:22Z PPU: model size in memory right after the refresh: 91.9 MB
```
