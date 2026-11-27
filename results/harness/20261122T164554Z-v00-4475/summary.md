# Harness run 20261122T164554Z-v00-4475

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: b759fbe4-87c0-49b9-9c65-623c6ab7217e
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 617 MB, Power Query 551 MB, duration 1 min, CPU 110 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 84b805dd-6b9e-488f-b0ca-5f64367f0e91, 2026-11-22T16:48:33.513 to 2026-11-22T16:49:42.187, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-1m-v1: refreshed, peak 1,611 MB (2026-11-22T14:22:50Z).
  - Peak change: -994 MB (-61.7%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (21%); F16 5,054 MB: fits (12%); F32 10,174 MB: fits (6%); F64 25,534 MB: fits (2%); PPU 102,334 MB: fits (1%); F2-csv 3,000 MB: fits (21%); F2-sql 3,000 MB: fits (21%); F64-NE 25,534 MB: fits (2%); F64-NE-csv 25,534 MB: fits (2%); F64-NE-api 25,534 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint         61.1     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         60.3    18.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         54.6    18.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         54.1    18.4 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.3    11.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.1    10.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.9     2.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          6.1     0.6       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          5.5     0.1       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          5.5     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          5.4     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          5.1     0.1       0
```

## Log

```
2026-11-22T16:46:21Z run 20261122T164554Z-v00-4475: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T16:46:24Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T16:46:43Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-22T16:48:15Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T16:48:15Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T16:48:33Z F64-NE-api: model size in memory before the refresh: 66.2 MB
2026-11-22T16:48:33Z F64-NE-api: refresh started, request 84b805dd-6b9e-488f-b0ca-5f64367f0e91
2026-11-22T16:49:44Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T16:49:44Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T16:51:20Z F64-NE-api: ExecutionMetrics event found
2026-11-22T16:52:10Z F64-NE-api: model size in memory right after the refresh: 92.7 MB
```
