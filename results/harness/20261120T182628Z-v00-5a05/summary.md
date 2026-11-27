# Harness run 20261120T182628Z-v00-5a05

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 3d2326b5-51dd-410d-b944-c8d47a4638bf
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 609 MB, Power Query 591 MB, duration 2 min, CPU 172 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request d9b1c15a-6bc5-4aee-ad20-02e4648a3b71, 2026-11-20T18:27:39.453 to 2026-11-20T18:29:57.907, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v00-baseline on F64-NE-csv data-1m-v1.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: fits (20%); F16 5,120 MB: fits (12%); F32 10,240 MB: fits (6%); F64 25,600 MB: fits (2%); PPU 102,400 MB: fits (1%); F2-csv 3,066 MB: fits (20%); F2-sql 3,066 MB: fits (20%); F64-NE 25,600 MB: fits (2%); F64-NE-csv 25,600 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        130.2     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        129.6    20.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        127.9    20.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        127.5    20.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.3    11.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.1    10.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.0     1.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.5     1.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          4.4     1.4  104990
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          2.5     0.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.3     0.6       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18           ExecuteSql          2.2     0.0       0
```

## Log

```
2026-11-20T18:27:12Z run 20261120T182628Z-v00-5a05: variant=v00-baseline data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T18:27:19Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T18:27:20Z F64-NE-csv: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T18:27:22Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T18:27:39Z F64-NE-csv: model size in memory before the refresh: 0.0 MB
2026-11-20T18:27:39Z F64-NE-csv: refresh started, request d9b1c15a-6bc5-4aee-ad20-02e4648a3b71
2026-11-20T18:30:20Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T18:30:20Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T18:31:09Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T18:32:15Z F64-NE-csv: model size in memory right after the refresh: 92.7 MB
```
