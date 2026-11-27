# Harness run 20261120T184555Z-v21-5a05

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 54d99f12-6d3c-4e0f-91f2-bc0fbd906c72
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 5,524 MB, Power Query 5,275 MB, duration 3 min, CPU 339 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 6834d69b-0ac0-4d6d-b7f4-a527e2c6bf2c, 2026-11-20T18:46:54.1 to 2026-11-20T18:49:41.163, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v21-pq-group-by on F64-NE-csv data-1m-v1.
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T18:32:14Z): peak 5,524 MB vs 609 MB (+4,915 MB), Power Query 5,275 MB vs 591 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (180%); F16 5,120 MB: OVER (108%); F32 10,240 MB: fits (54%); F64 25,600 MB: fits (22%); PPU 102,400 MB: fits (5%); F2-csv 3,066 MB: OVER (180%); F2-sql 3,066 MB: OVER (180%); F64-NE 25,600 MB: fits (22%); F64-NE-csv 25,600 MB: fits (22%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint        158.8     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh        155.0     2.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        130.8    20.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        128.9    20.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        128.6    20.4 2349091
                         Customer Stats.Customer Stats           ExecuteSql         99.4     0.0       0
                         Customer Stats.Customer Stats              Process         55.5     2.4       0
                         Customer Stats.Customer Stats             ReadData         54.8     2.0  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.1    11.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.9     9.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.6     1.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.6     1.9       0
```

## Log

```
2026-11-20T18:46:27Z run 20261120T184555Z-v21-5a05: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T18:46:34Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T18:46:36Z F64-NE-csv: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T18:46:37Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T18:46:54Z F64-NE-csv: model size in memory before the refresh: 0.0 MB
2026-11-20T18:46:54Z F64-NE-csv: refresh started, request 6834d69b-0ac0-4d6d-b7f4-a527e2c6bf2c
2026-11-20T18:50:04Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T18:50:05Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T18:50:54Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T18:50:56Z F64-NE-csv: model size in memory right after the refresh: 118.6 MB
```
