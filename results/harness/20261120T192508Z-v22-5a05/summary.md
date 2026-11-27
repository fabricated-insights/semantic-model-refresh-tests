# Harness run 20261120T192508Z-v22-5a05

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 1fa1b477-3a32-46f6-b2dc-9f008ee0d09b
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 696 MB, Power Query 522 MB, duration 1 min, CPU 122 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request e2c5b260-d8ef-4e0a-8034-eeab47f5bb68, 2026-11-20T19:28:26.39 to 2026-11-20T19:29:43.99, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v22-dax-calc-columns on F64-NE-csv data-1m-v1.
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T18:32:14Z): peak 696 MB vs 609 MB (+87 MB), Power Query 522 MB vs 591 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: fits (23%); F16 5,120 MB: fits (14%); F32 10,240 MB: fits (7%); F64 25,600 MB: fits (3%); PPU 102,400 MB: fits (1%); F2-csv 3,066 MB: fits (23%); F2-sql 3,066 MB: fits (23%); F64-NE 25,600 MB: fits (3%); F64-NE-csv 25,600 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         67.7     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         59.5    22.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.5    22.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         56.1    22.4 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.2    11.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.0     9.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.6     1.8       0
                                                  Sales.Sales Line Label       TabularRefresh          5.5     5.3       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.3     0.7       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          3.1     0.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.0     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.9     1.7  104990
```

## Log

```
2026-11-20T19:27:46Z run 20261120T192508Z-v22-5a05: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T19:27:58Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T19:27:59Z F64-NE-csv: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-20T19:28:01Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T19:28:26Z F64-NE-csv: model size in memory before the refresh: 0.0 MB
2026-11-20T19:28:26Z F64-NE-csv: refresh started, request e2c5b260-d8ef-4e0a-8034-eeab47f5bb68
2026-11-20T19:30:07Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T19:30:07Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T19:32:43Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T19:32:45Z F64-NE-csv: model size in memory right after the refresh: 132.6 MB
```
