# Harness run 20261122T150604Z-v21-4475

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: d7b2c427-bb90-47d9-9b27-5f5cd1a4a614
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,464 MB, Power Query 3,286 MB, duration 2 min, CPU 283 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 8f690720-30c0-450c-a5b7-b0059ebe32c1, 2026-11-22T15:08:38.13 to 2026-11-22T15:11:00.61, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-api data-1m-v1: refreshed, peak 3,410 MB (2026-11-22T15:05:23Z).
  - Peak change: +54 MB (+1.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 3,464 MB vs 1,611 MB (+1,853 MB), Power Query 3,286 MB vs 1,592 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (118%); F16 5,001 MB: fits (69%); F32 10,121 MB: fits (34%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (118%); F2-sql 2,947 MB: OVER (118%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint        133.9     0.1       0
                                           Customer Stats.Customer Stats       TabularRefresh        128.9     2.5       0
                                           Customer Stats.Customer Stats           ExecuteSql        109.6     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         71.1    21.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         67.3    21.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         66.7    20.8 2349091
                                           Customer Stats.Customer Stats              Process         18.8     2.4       0
                                           Customer Stats.Customer Stats             ReadData         18.2     2.0  471482
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.2    12.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.0    10.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.1     2.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          4.7     0.8       0
```

## Log

```
2026-11-22T15:06:29Z run 20261122T150604Z-v21-4475: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T15:06:31Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T15:06:50Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (13 files)
2026-11-22T15:08:21Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T15:08:21Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T15:08:38Z F64-NE-api: model size in memory before the refresh: 118.6 MB
2026-11-22T15:08:38Z F64-NE-api: refresh started, request 8f690720-30c0-450c-a5b7-b0059ebe32c1
2026-11-22T15:11:18Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T15:11:19Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T15:12:54Z F64-NE-api: ExecutionMetrics event found
2026-11-22T15:12:56Z F64-NE-api: model size in memory right after the refresh: 118.6 MB
```
