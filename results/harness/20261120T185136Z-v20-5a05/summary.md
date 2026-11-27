# Harness run 20261120T185136Z-v20-5a05

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 56c8c9e5-867d-448f-89a7-08bd23739678
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 7,121 MB, Power Query 6,867 MB, duration 15 min, CPU 1,197 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 56600c08-6da5-4549-b53f-218b845bb819, 2026-11-20T18:52:38.65 to 2026-11-20T19:07:49.657, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v20-pq-sort on F64-NE-csv data-1m-v1.
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T18:32:14Z): peak 7,121 MB vs 609 MB (+6,512 MB), Power Query 6,867 MB vs 591 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (232%); F16 5,120 MB: OVER (139%); F32 10,240 MB: fits (70%); F64 25,600 MB: fits (28%); PPU 102,400 MB: fits (7%); F2-csv 3,066 MB: OVER (232%); F2-sql 3,066 MB: OVER (232%); F64-NE 25,600 MB: fits (28%); F64-NE-csv 25,600 MB: fits (28%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        901.7     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        898.8    20.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        552.5    20.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        552.1    20.6 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        346.2     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.0     9.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.8     7.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.3     2.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          6.0     2.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          5.9     2.0  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.1     0.7       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          2.3     0.1       0
```

## Log

```
2026-11-20T18:52:12Z run 20261120T185136Z-v20-5a05: variant=v20-pq-sort data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T18:52:20Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T18:52:21Z F64-NE-csv: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T18:52:22Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T18:52:38Z F64-NE-csv: model size in memory before the refresh: 0.0 MB
2026-11-20T18:52:38Z F64-NE-csv: refresh started, request 56600c08-6da5-4549-b53f-218b845bb819
2026-11-20T19:07:51Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T19:07:51Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T19:10:27Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T19:10:30Z F64-NE-csv: model size in memory right after the refresh: 91.9 MB
```
