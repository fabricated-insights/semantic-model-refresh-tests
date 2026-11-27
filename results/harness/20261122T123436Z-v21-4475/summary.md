# Harness run 20261122T123436Z-v21-4475

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 4e07ed54-ff61-4ac7-989b-2f743c970fd3
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,480 MB, Power Query 3,303 MB, duration 2 min, CPU 230 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 8ca6623b-5d04-4935-af61-83f8b528c45d, 2026-11-22T12:38:49.217 to 2026-11-22T12:40:49.823, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-api data-1m-v1: refreshed, peak 3,460 MB (2026-11-22T12:34:04Z).
  - Peak change: +20 MB (+0.6%).
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 3,480 MB vs 1,704 MB (+1,776 MB), Power Query 3,303 MB vs 1,680 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (118%); F16 5,001 MB: fits (70%); F32 10,121 MB: fits (34%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (118%); F2-sql 2,947 MB: OVER (118%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint        110.3     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        104.5     2.3       0
                         Customer Stats.Customer Stats           ExecuteSql         86.3     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         63.3    20.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         61.4    20.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         61.1    20.1 2349091
                         Customer Stats.Customer Stats              Process         18.1     2.2       0
                         Customer Stats.Customer Stats             ReadData         17.5     1.8  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.6    11.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.5    10.4       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.9     1.9       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          3.0     0.1       0
```

## Log

```
2026-11-22T12:36:36Z run 20261122T123436Z-v21-4475: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T12:36:39Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T12:36:57Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (13 files)
2026-11-22T12:38:28Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T12:38:29Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T12:38:49Z F64-NE-api: model size in memory before the refresh: 118.6 MB
2026-11-22T12:38:49Z F64-NE-api: refresh started, request 8ca6623b-5d04-4935-af61-83f8b528c45d
2026-11-22T12:40:59Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T12:41:00Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T12:43:36Z F64-NE-api: ExecutionMetrics event found
2026-11-22T12:43:39Z F64-NE-api: model size in memory right after the refresh: 118.6 MB
```
