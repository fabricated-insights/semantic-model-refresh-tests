# Harness run 20261122T145816Z-v21-4475

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: c52dae25-776c-4d4a-9b73-0780d8211e14
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,410 MB, Power Query 3,232 MB, duration 2 min, CPU 250 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request e5e6c192-8b54-4601-ac10-2a4b9e68c3ef, 2026-11-22T15:01:35.59 to 2026-11-22T15:03:38.15, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-api data-1m-v1: refreshed, peak 3,480 MB (2026-11-22T12:43:38Z).
  - Peak change: -70 MB (-2.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 3,410 MB vs 1,611 MB (+1,799 MB), Power Query 3,232 MB vs 1,592 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (115%); F16 5,028 MB: fits (68%); F32 10,148 MB: fits (34%); F64 25,508 MB: fits (13%); PPU 102,308 MB: fits (3%); F2-csv 2,974 MB: OVER (115%); F2-sql 2,974 MB: OVER (115%); F64-NE 25,508 MB: fits (13%); F64-NE-csv 25,508 MB: fits (13%); F64-NE-api 25,508 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint        112.2     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        108.4     2.4       0
                         Customer Stats.Customer Stats           ExecuteSql         93.3     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         76.4    23.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         71.1    23.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         70.6    23.2 2349091
                         Customer Stats.Customer Stats              Process         14.8     2.4       0
                         Customer Stats.Customer Stats             ReadData         14.2     1.9  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.2    12.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.9    10.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.5     2.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          5.0     0.0       0
```

## Log

```
2026-11-22T14:59:01Z run 20261122T145816Z-v21-4475: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T14:59:03Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T14:59:38Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (13 files)
2026-11-22T15:01:10Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T15:01:10Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T15:01:35Z F64-NE-api: model size in memory before the refresh: 92.1 MB
2026-11-22T15:01:35Z F64-NE-api: refresh started, request e5e6c192-8b54-4601-ac10-2a4b9e68c3ef
2026-11-22T15:03:46Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T15:03:46Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T15:05:22Z F64-NE-api: ExecutionMetrics event found
2026-11-22T15:05:24Z F64-NE-api: model size in memory right after the refresh: 118.6 MB
```
