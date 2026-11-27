# Harness run 20261120T195430Z-v21-5a05

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: c295726b-1d44-42c9-9048-093d2738cdfe
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 5,517 MB, Power Query 5,271 MB, duration 3 min, CPU 357 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request d4be2856-ce5d-4949-b062-f3cde7f2e9b7, 2026-11-20T19:57:15.397 to 2026-11-20T20:00:16.707, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-csv data-1m-v1: refreshed, peak 5,524 MB (2026-11-20T18:50:55Z).
  - Peak change: -7 MB (-0.1%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T19:38:43Z): peak 5,517 MB vs 373 MB (+5,144 MB), Power Query 5,271 MB vs 190 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (187%); F16 5,001 MB: OVER (110%); F32 10,121 MB: fits (55%); F64 25,481 MB: fits (22%); PPU 102,281 MB: fits (5%); F2-csv 2,947 MB: OVER (187%); F2-sql 2,947 MB: OVER (187%); F64-NE 25,481 MB: fits (22%); F64-NE-csv 25,481 MB: fits (22%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint        173.4     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        169.1     2.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        132.5    21.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        130.9    21.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        130.5    21.0 2349091
                         Customer Stats.Customer Stats           ExecuteSql        104.9     0.0       0
                         Customer Stats.Customer Stats              Process         64.0     2.4       0
                         Customer Stats.Customer Stats             ReadData         63.4     2.0  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.1    11.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.9     9.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.4     1.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.7     1.7       0
```

## Log

```
2026-11-20T19:56:38Z run 20261120T195430Z-v21-5a05: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T19:56:44Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T19:56:45Z F64-NE-csv: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T19:56:47Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T19:57:15Z F64-NE-csv: model size in memory before the refresh: 118.6 MB
2026-11-20T19:57:15Z F64-NE-csv: refresh started, request d4be2856-ce5d-4949-b062-f3cde7f2e9b7
2026-11-20T20:00:26Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T20:00:26Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T20:02:07Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T20:02:09Z F64-NE-csv: model size in memory right after the refresh: 118.6 MB
```
