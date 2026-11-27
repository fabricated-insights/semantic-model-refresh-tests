# Harness run 20261120T211233Z-v20-5a05

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: eafe55b3-40ad-42ba-9b87-7b186a4d9712
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 7,205 MB, Power Query 6,948 MB, duration 10 min, CPU 813 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 4d364a66-8ded-4673-a89e-e88cc4845f9c, 2026-11-20T21:13:41.66 to 2026-11-20T21:23:55.05, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64-NE-csv data-1m-v1: refreshed, peak 7,198 MB (2026-11-20T20:18:12Z).
  - Peak change: +7 MB (+0.1%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T20:45:40Z): peak 7,205 MB vs 376 MB (+6,829 MB), Power Query 6,948 MB vs 193 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (242%); F16 5,028 MB: OVER (143%); F32 10,148 MB: fits (71%); F64 25,508 MB: fits (28%); PPU 102,308 MB: fits (7%); F2-csv 2,974 MB: OVER (242%); F2-sql 2,974 MB: OVER (242%); F64-NE 25,508 MB: fits (28%); F64-NE-csv 25,508 MB: fits (28%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        605.7     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        597.4    18.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        313.3    18.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        313.0    18.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        283.9     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.5     1.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.2     7.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.1     6.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.6     1.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          4.5     1.6  104990
                                                                                       Commit          4.0     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.5     0.6       0
```

## Log

```
2026-11-20T21:13:09Z run 20261120T211233Z-v20-5a05: variant=v20-pq-sort data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T21:13:22Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T21:13:23Z F64-NE-csv: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T21:13:23Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T21:13:41Z F64-NE-csv: model size in memory before the refresh: 91.9 MB
2026-11-20T21:13:42Z F64-NE-csv: refresh started, request 4d364a66-8ded-4673-a89e-e88cc4845f9c
2026-11-20T21:24:24Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T21:24:24Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T21:26:00Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T21:26:03Z F64-NE-csv: model size in memory right after the refresh: 91.9 MB
```
