# Harness run 20261122T114840Z-v00-4475

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: e84c4005-1d6d-463c-8c68-8c7a46ab09c3
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,704 MB, Power Query 1,680 MB, duration 1 min, CPU 79 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 31248670-03ec-490c-ab92-c61cacc85d28, 2026-11-22T11:51:15.07 to 2026-11-22T11:52:07.647, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-1m-v1: refreshed, peak 617 MB (2026-11-22T11:48:06Z).
  - Peak change: +1,087 MB (+176.2%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (57%); F16 5,027 MB: fits (34%); F32 10,147 MB: fits (17%); F64 25,507 MB: fits (7%); PPU 102,307 MB: fits (2%); F2-csv 2,973 MB: fits (57%); F2-sql 2,973 MB: fits (57%); F64-NE 25,507 MB: fits (7%); F64-NE-csv 25,507 MB: fits (7%); F64-NE-api 25,507 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint         46.2     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         45.6    15.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         44.3    15.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         43.1    15.0 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.2    10.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.1     9.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.9     1.3       0
                                                                     Commit          3.6     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.0     1.3       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.9     1.2  104990
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          1.9     0.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql          1.7     0.0       0
```

## Log

```
2026-11-22T11:49:14Z run 20261122T114840Z-v00-4475: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T11:49:16Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T11:49:26Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-22T11:50:57Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T11:50:58Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T11:51:14Z F64-NE-api: model size in memory before the refresh: 92.7 MB
2026-11-22T11:51:15Z F64-NE-api: refresh started, request 31248670-03ec-490c-ab92-c61cacc85d28
2026-11-22T11:52:25Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T11:52:25Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T11:54:01Z F64-NE-api: ExecutionMetrics event found
2026-11-22T11:54:02Z F64-NE-api: model size in memory right after the refresh: 92.7 MB
```
