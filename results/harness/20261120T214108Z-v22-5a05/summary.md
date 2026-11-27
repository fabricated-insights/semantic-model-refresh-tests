# Harness run 20261120T214108Z-v22-5a05

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 9394ace6-f88e-4597-91cb-91555b9c1f5f
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 775 MB, Power Query 445 MB, duration 1 min, CPU 119 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request e6d727b3-3307-4dae-b699-8c02cac1e7bf, 2026-11-20T21:44:35.877 to 2026-11-20T21:45:50.263, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-csv data-1m-v1: refreshed, peak 697 MB (2026-11-20T20:37:26Z).
  - Peak change: +78 MB (+11.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T20:45:40Z): peak 775 MB vs 376 MB (+399 MB), Power Query 445 MB vs 193 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 133 MB. The refresh may use the SKU maximum minus this: 25,467 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,933 MB: fits (26%); F16 4,987 MB: fits (16%); F32 10,107 MB: fits (8%); F64 25,467 MB: fits (3%); PPU 102,267 MB: fits (1%); F2-csv 2,933 MB: fits (26%); F2-sql 2,933 MB: fits (26%); F64-NE 25,467 MB: fits (3%); F64-NE-csv 25,467 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         64.8     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         57.7    22.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.3    22.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         55.8    22.4 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.4    11.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.2     9.2       0
                                Sales.Sales Line Label       TabularRefresh          5.6     5.4       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.7     1.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.8     1.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.6     1.8  104990
                                   Sales.Customer Name       TabularRefresh          2.4     1.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          1.6     2.8       0
```

## Log

```
2026-11-20T21:43:56Z run 20261120T214108Z-v22-5a05: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T21:44:08Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T21:44:10Z F64-NE-csv: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-20T21:44:10Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T21:44:35Z F64-NE-csv: model size in memory before the refresh: 132.6 MB
2026-11-20T21:44:36Z F64-NE-csv: refresh started, request e6d727b3-3307-4dae-b699-8c02cac1e7bf
2026-11-20T21:46:16Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T21:46:16Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T21:48:53Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T21:48:55Z F64-NE-csv: model size in memory right after the refresh: 132.6 MB
```
