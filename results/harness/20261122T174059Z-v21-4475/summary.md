# Harness run 20261122T174059Z-v21-4475

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 8db32778-35aa-4cd1-a249-de62f99b17b8
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,398 MB, Power Query 3,218 MB, duration 2 min, CPU 257 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request f7e48f32-14e3-4b6b-a4ef-01a6d4a4444c, 2026-11-22T17:46:14.803 to 2026-11-22T17:48:30.85, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-api data-1m-v1: refreshed, peak 3,478 MB (2026-11-22T17:40:07Z).
  - Peak change: -80 MB (-2.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 3,398 MB vs 1,860 MB (+1,538 MB), Power Query 3,218 MB vs 1,844 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (115%); F16 5,001 MB: fits (68%); F32 10,121 MB: fits (34%); F64 25,481 MB: fits (13%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (115%); F2-sql 2,947 MB: OVER (115%); F64-NE 25,481 MB: fits (13%); F64-NE-csv 25,481 MB: fits (13%); F64-NE-api 25,481 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint        127.1     0.1       0
                                           Customer Stats.Customer Stats       TabularRefresh        123.2     2.4       0
                                           Customer Stats.Customer Stats           ExecuteSql        100.2     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         60.6    18.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         57.8    18.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         57.5    18.4 2349091
                                           Customer Stats.Customer Stats              Process         22.5     2.3       0
                                           Customer Stats.Customer Stats             ReadData         21.9     1.9  471482
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.9    11.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.8     9.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.0     1.7       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          4.9     0.7       0
```

## Log

```
2026-11-22T17:43:33Z run 20261122T174059Z-v21-4475: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T17:43:36Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T17:43:54Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (13 files)
2026-11-22T17:45:26Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T17:45:26Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T17:46:14Z F64-NE-api: model size in memory before the refresh: 118.6 MB
2026-11-22T17:46:14Z F64-NE-api: refresh started, request f7e48f32-14e3-4b6b-a4ef-01a6d4a4444c
2026-11-22T17:48:55Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T17:48:55Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T17:49:44Z F64-NE-api: ExecutionMetrics event found
2026-11-22T17:50:02Z F64-NE-api: model size in memory right after the refresh: 118.6 MB
```
