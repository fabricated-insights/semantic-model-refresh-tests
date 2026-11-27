# Harness run 20261122T173044Z-v21-4475

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 9e5dd72a-3c80-43fc-92f0-1cdb512fa7c7
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,478 MB, Power Query 3,302 MB, duration 2 min, CPU 284 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 6693fa48-37fc-4812-933c-3fabb8582eee, 2026-11-22T17:35:17.96 to 2026-11-22T17:37:50.847, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-api data-1m-v1: refreshed, peak 3,464 MB (2026-11-22T15:12:55Z).
  - Peak change: +14 MB (+0.4%).
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 3,478 MB vs 1,860 MB (+1,618 MB), Power Query 3,302 MB vs 1,844 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (117%); F16 5,028 MB: fits (69%); F32 10,148 MB: fits (34%); F64 25,508 MB: fits (14%); PPU 102,308 MB: fits (3%); F2-csv 2,974 MB: OVER (117%); F2-sql 2,974 MB: OVER (117%); F64-NE 25,508 MB: fits (14%); F64-NE-csv 25,508 MB: fits (14%); F64-NE-api 25,508 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint        143.8     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        139.8     2.3       0
                         Customer Stats.Customer Stats           ExecuteSql        117.5     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         62.7    19.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         59.2    19.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         58.8    18.8 2349091
                         Customer Stats.Customer Stats              Process         21.9     2.2       0
                         Customer Stats.Customer Stats             ReadData         21.4     1.8  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.6    11.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.5    10.5       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.8     1.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          3.2     0.0       0
```

## Log

```
2026-11-22T17:32:59Z run 20261122T173044Z-v21-4475: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T17:33:02Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T17:33:21Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (13 files)
2026-11-22T17:34:52Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T17:34:53Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T17:35:17Z F64-NE-api: model size in memory before the refresh: 92.1 MB
2026-11-22T17:35:18Z F64-NE-api: refresh started, request 6693fa48-37fc-4812-933c-3fabb8582eee
2026-11-22T17:37:58Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T17:37:58Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T17:39:34Z F64-NE-api: ExecutionMetrics event found
2026-11-22T17:40:08Z F64-NE-api: model size in memory right after the refresh: 118.6 MB
```
