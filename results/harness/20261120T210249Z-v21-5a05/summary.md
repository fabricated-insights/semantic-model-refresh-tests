# Harness run 20261120T210249Z-v21-5a05

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 03da2e36-ed6a-49f0-b974-ae07fb4c552e
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 5,522 MB, Power Query 5,253 MB, duration 4 min, CPU 454 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 5b6c376c-5802-4ea9-bf84-97237b19d585, 2026-11-20T21:06:19.737 to 2026-11-20T21:10:22.397, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-csv data-1m-v1: refreshed, peak 5,517 MB (2026-11-20T20:02:08Z).
  - Peak change: +5 MB (+0.1%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T20:45:40Z): peak 5,522 MB vs 376 MB (+5,146 MB), Power Query 5,253 MB vs 193 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (187%); F16 5,001 MB: OVER (110%); F32 10,121 MB: fits (55%); F64 25,481 MB: fits (22%); PPU 102,281 MB: fits (5%); F2-csv 2,947 MB: OVER (187%); F2-sql 2,947 MB: OVER (187%); F64-NE 25,481 MB: fits (22%); F64-NE-csv 25,481 MB: fits (22%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint        233.0     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        229.4     2.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        154.0    23.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        153.4    23.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        152.9    23.0 2349091
                         Customer Stats.Customer Stats           ExecuteSql        127.2     0.0       0
                         Customer Stats.Customer Stats              Process        102.1     2.6       0
                         Customer Stats.Customer Stats             ReadData        101.5     2.1  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         12.2    13.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         12.0    12.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.2     2.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          5.6     2.0       0
```

## Log

```
2026-11-20T21:05:41Z run 20261120T210249Z-v21-5a05: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T21:05:48Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T21:05:50Z F64-NE-csv: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T21:05:50Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T21:06:19Z F64-NE-csv: model size in memory before the refresh: 118.6 MB
2026-11-20T21:06:19Z F64-NE-csv: refresh started, request 5b6c376c-5802-4ea9-bf84-97237b19d585
2026-11-20T21:10:31Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T21:10:31Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T21:12:07Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T21:12:11Z F64-NE-csv: model size in memory right after the refresh: 118.6 MB
```
