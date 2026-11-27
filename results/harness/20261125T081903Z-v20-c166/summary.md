# Harness run 20261125T081903Z-v20-c166

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 7667f81a-254d-476c-8d88-c1908c8b9cd8
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 5,138 MB, Power Query 4,874 MB, duration 6 min, CPU 471 s, rows 2,561,140, model 72 MB (Backup step in XMLA trace)
- Refresh request 2de351a7-0fac-44df-b5e6-8bcac0422f4f, 2026-11-25T08:22:06.64 to 2026-11-25T08:28:05.88, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v20-pq-sort on PPU data-1m-v1: refreshed, peak 5,215 MB (2026-11-25T02:04:50Z).
  - Peak change: -77 MB (-1.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 5,138 MB vs 604 MB (+4,534 MB), Power Query 4,874 MB vs 529 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 102,308 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (173%); F16 5,028 MB: OVER (102%); F32 10,148 MB: fits (51%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (173%); F2-sql 2,974 MB: OVER (173%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    6507a4e8-9e64-476c-92dd-186299e9d72f TabularSequencePoint        351.0     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        345.8    18.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        252.1    18.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        251.8    18.4 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         93.7     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.3     7.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.2     6.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.6     1.4       0
                                                                    <NA>               Commit          4.0     0.0    <NA>
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.8     0.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.6     1.4       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.5     1.4  104990
```

## Log

```
2026-11-25T08:21:13Z run 20261125T081903Z-v20-c166: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T08:21:22Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T08:21:24Z PPU: v20-pq-sort is 6507a4e8-9e64-476c-92dd-186299e9d72f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T08:22:02Z PPU: model size in memory before the refresh: 91.9 MB
2026-11-25T08:22:06Z PPU: trace started (full)
2026-11-25T08:22:06Z PPU: refresh started, request 2de351a7-0fac-44df-b5e6-8bcac0422f4f
2026-11-25T08:28:18Z PPU: refresh refreshed (Completed) 
2026-11-25T08:28:49Z PPU: trace captured 255 events: ProgressReportEnd 236, CommandEnd 10, ExecutionMetrics 9
2026-11-25T08:28:50Z PPU: model size in memory right after the refresh: 91.9 MB
```
