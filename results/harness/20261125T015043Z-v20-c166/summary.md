# Harness run 20261125T015043Z-v20-c166

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 8ae49409-b300-4f4d-aea4-38bd2ad8bc35
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 5,122 MB, Power Query 4,896 MB, duration 4 min, CPU 263 s, rows 2,561,140, model 72 MB (Backup step in XMLA trace)
- Refresh request 14efa807-b225-4809-8703-ed7052a59ec9, 2026-11-25T01:51:44.873 to 2026-11-25T01:55:34.373, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v20-pq-sort on PPU data-1m-v1: refreshed, peak 5,144 MB (2026-11-24T19:07:32Z).
  - Peak change: -22 MB (-0.4%).
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 102,308 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (172%); F16 5,028 MB: OVER (102%); F32 10,148 MB: fits (50%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (172%); F2-sql 2,974 MB: OVER (172%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    6507a4e8-9e64-476c-92dd-186299e9d72f TabularSequencePoint        221.6     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        218.6    21.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        116.2    21.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        115.8    20.9 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        102.3     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.2    10.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          8.0     8.0       0
                                                                    <NA>               Commit          4.9     0.0    <NA>
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.1     1.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.5     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.4     1.8  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.4     0.7       0
```

## Log

```
2026-11-25T01:51:11Z run 20261125T015043Z-v20-c166: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T01:51:19Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T01:51:20Z PPU: v20-pq-sort is 6507a4e8-9e64-476c-92dd-186299e9d72f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T01:51:41Z PPU: model size in memory before the refresh: 91.9 MB
2026-11-25T01:51:44Z PPU: trace started (full)
2026-11-25T01:51:45Z PPU: refresh started, request 14efa807-b225-4809-8703-ed7052a59ec9
2026-11-25T01:55:55Z PPU: refresh refreshed (Completed) 
2026-11-25T01:56:26Z PPU: trace captured 254 events: ProgressReportEnd 236, CommandEnd 10, ExecutionMetrics 8
2026-11-25T01:56:27Z PPU: model size in memory right after the refresh: 91.9 MB
```
