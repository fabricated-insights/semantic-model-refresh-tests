# Harness run 20261120T193320Z-v00-5a05

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: bc8069a3-0c8b-469e-9644-f23c93104a87
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 373 MB, Power Query 190 MB, duration 2 min, CPU 181 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request d413bab7-f43b-4fda-85a0-2d10086a4c5a, 2026-11-20T19:34:25.69 to 2026-11-20T19:36:46.637, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-csv data-1m-v1: refreshed, peak 609 MB (2026-11-20T18:32:14Z).
  - Peak change: -236 MB (-38.8%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (13%); F16 5,027 MB: fits (7%); F32 10,147 MB: fits (4%); F64 25,507 MB: fits (1%); PPU 102,307 MB: fits (0%); F2-csv 2,973 MB: fits (13%); F2-sql 2,973 MB: fits (13%); F64-NE 25,507 MB: fits (1%); F64-NE-csv 25,507 MB: fits (1%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        132.1     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        131.4    22.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        129.3    22.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        128.9    21.9 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.4    12.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.2    10.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.8     1.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.7     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          4.4     1.7  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.4     0.6       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          2.4     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          2.1     0.1       0
```

## Log

```
2026-11-20T19:33:59Z run 20261120T193320Z-v00-5a05: variant=v00-baseline data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T19:34:07Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T19:34:09Z F64-NE-csv: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T19:34:09Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T19:34:25Z F64-NE-csv: model size in memory before the refresh: 92.7 MB
2026-11-20T19:34:25Z F64-NE-csv: refresh started, request d413bab7-f43b-4fda-85a0-2d10086a4c5a
2026-11-20T19:37:06Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T19:37:06Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T19:38:42Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T19:38:44Z F64-NE-csv: model size in memory right after the refresh: 92.7 MB
```
