# Harness run 20261120T203045Z-v22-5a05

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 74fb5fb1-6356-4599-95b3-0fb20a84e77d
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 697 MB, Power Query 336 MB, duration 1 min, CPU 123 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request 7e0a0cf1-c863-4dc0-8d3b-f5a46157bff4, 2026-11-20T20:34:09.473 to 2026-11-20T20:35:27.29, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-csv data-1m-v1: refreshed, peak 696 MB (2026-11-20T19:32:44Z).
  - Peak change: +1 MB (+0.1%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T19:38:43Z): peak 697 MB vs 373 MB (+324 MB), Power Query 336 MB vs 190 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 133 MB. The refresh may use the SKU maximum minus this: 25,467 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,933 MB: fits (24%); F16 4,987 MB: fits (14%); F32 10,107 MB: fits (7%); F64 25,467 MB: fits (3%); PPU 102,267 MB: fits (1%); F2-csv 2,933 MB: fits (24%); F2-sql 2,933 MB: fits (24%); F64-NE 25,467 MB: fits (3%); F64-NE-csv 25,467 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         67.0     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         59.4    23.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.9    22.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         56.5    22.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.4    11.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.2     9.2       0
                                                  Sales.Sales Line Label       TabularRefresh          5.4     5.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.9     1.8       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.9     0.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.6     1.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.4     1.7  104990
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          2.4     0.0       0
```

## Log

```
2026-11-20T20:33:33Z run 20261120T203045Z-v22-5a05: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T20:33:41Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T20:33:43Z F64-NE-csv: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-20T20:33:43Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T20:34:09Z F64-NE-csv: model size in memory before the refresh: 132.6 MB
2026-11-20T20:34:09Z F64-NE-csv: refresh started, request 7e0a0cf1-c863-4dc0-8d3b-f5a46157bff4
2026-11-20T20:35:50Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T20:35:50Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T20:37:25Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T20:37:27Z F64-NE-csv: model size in memory right after the refresh: 132.6 MB
```
