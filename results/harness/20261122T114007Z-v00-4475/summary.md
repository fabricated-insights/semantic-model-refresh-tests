# Harness run 20261122T114007Z-v00-4475

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 45d358e6-f18a-444c-b001-e0904210a36e
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 617 MB, Power Query 528 MB, duration 1 min, CPU 88 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 6bfed020-ac94-45ab-9f27-39f173d029ff, 2026-11-22T11:45:19.637 to 2026-11-22T11:46:16.973, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v00-baseline on F64-NE-api data-1m-v1.
- Model size in memory when the full refresh started: 705 MB. The refresh may use the SKU maximum minus this: 24,895 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,361 MB: fits (26%); F16 4,415 MB: fits (14%); F32 9,535 MB: fits (6%); F64 24,895 MB: fits (2%); PPU 101,695 MB: fits (1%); F2-csv 2,361 MB: fits (26%); F2-sql 2,361 MB: fits (26%); F64-NE 24,895 MB: fits (2%); F64-NE-csv 24,895 MB: fits (2%); F64-NE-api 24,895 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint         50.1     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         49.5    14.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         45.5    14.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         44.6    14.7 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.3    10.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.2     9.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.3     1.4       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          4.5     0.4       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          4.0     0.1       0
                                                                                       Commit          3.9     0.0       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          3.8     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          3.8     0.0       0
```

## Log

```
2026-11-22T11:42:45Z run 20261122T114007Z-v00-4475: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T11:42:48Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T11:43:06Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-22T11:44:38Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T11:44:38Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T11:45:19Z F64-NE-api: model size in memory before the refresh: 705.3 MB
2026-11-22T11:45:19Z F64-NE-api: refresh started, request 6bfed020-ac94-45ab-9f27-39f173d029ff
2026-11-22T11:46:30Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T11:46:30Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T11:48:05Z F64-NE-api: ExecutionMetrics event found
2026-11-22T11:48:07Z F64-NE-api: model size in memory right after the refresh: 92.7 MB
```
