# Harness run 20261120T200243Z-v20-5a05

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 55d6a1ab-dcea-42a0-a0b3-bea43990dfad
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 7,198 MB, Power Query 6,943 MB, duration 11 min, CPU 860 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 33c94c5b-5a73-4f5f-b620-8936b4bc59be, 2026-11-20T20:05:54.077 to 2026-11-20T20:16:34.8, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64-NE-csv data-1m-v1: refreshed, peak 7,121 MB (2026-11-20T19:10:29Z).
  - Peak change: +77 MB (+1.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T19:38:43Z): peak 7,198 MB vs 373 MB (+6,825 MB), Power Query 6,943 MB vs 190 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (242%); F16 5,028 MB: OVER (143%); F32 10,148 MB: fits (71%); F64 25,508 MB: fits (28%); PPU 102,308 MB: fits (7%); F2-csv 2,974 MB: OVER (242%); F2-sql 2,974 MB: OVER (242%); F64-NE 25,508 MB: fits (28%); F64-NE-csv 25,508 MB: fits (28%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        635.2     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        627.2    18.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        370.0    18.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        369.6    18.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        257.2     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.7     8.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.5     1.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.5     6.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.5     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          4.4     1.7  104990
                                                                                       Commit          4.1     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.5     0.7       0
```

## Log

```
2026-11-20T20:05:22Z run 20261120T200243Z-v20-5a05: variant=v20-pq-sort data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T20:05:27Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T20:05:28Z F64-NE-csv: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T20:05:28Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T20:05:53Z F64-NE-csv: model size in memory before the refresh: 91.9 MB
2026-11-20T20:05:54Z F64-NE-csv: refresh started, request 33c94c5b-5a73-4f5f-b620-8936b4bc59be
2026-11-20T20:16:36Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T20:16:36Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T20:18:11Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T20:18:14Z F64-NE-csv: model size in memory right after the refresh: 91.9 MB
```
