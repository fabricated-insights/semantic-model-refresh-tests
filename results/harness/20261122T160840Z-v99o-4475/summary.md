# Harness run 20261122T160840Z-v99o-4475

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 91b5588d-3ab2-4ba8-a4b9-49e3d2928e05
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,226 MB, Power Query 4,938 MB, duration 15 min, CPU 1,455 s, rows 21,583,972, model 100 MB (Backup step in SemanticModelLogs)
- Refresh request 69060703-a2b8-4e5c-966e-a19728f4feb2, 2026-11-22T16:14:00.337 to 2026-11-22T16:29:29.997, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99o-sorts on F64-NE-api data-1m-v1: refreshed, peak 5,212 MB (2026-11-22T16:08:05Z).
  - Peak change: +14 MB (+0.3%).
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 5,226 MB vs 1,611 MB (+3,615 MB), Power Query 4,938 MB vs 1,592 MB, model 100 MB vs 73 MB.
- Model size in memory when the full refresh started: 134 MB. The refresh may use the SKU maximum minus this: 25,466 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,932 MB: OVER (178%); F16 4,986 MB: OVER (105%); F32 10,106 MB: fits (52%); F64 25,466 MB: fits (21%); PPU 102,266 MB: fits (5%); F2-csv 2,932 MB: OVER (178%); F2-sql 2,932 MB: OVER (178%); F64-NE 25,466 MB: fits (21%); F64-NE-csv 25,466 MB: fits (21%); F64-NE-api 25,466 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        920.9     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        890.8    22.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        677.4    22.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        676.9    22.5 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        213.0     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.8     2.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.4     8.0       0
                                                  Sales.Sales Line Label       TabularRefresh          6.4     6.2       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          6.1     0.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.1     6.1       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          5.0     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          5.0     0.1       0
```

## Log

```
2026-11-22T16:11:17Z run 20261122T160840Z-v99o-4475: variant=v99o-sorts data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T16:11:19Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T16:11:41Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-22T16:13:12Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T16:13:13Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T16:14:00Z F64-NE-api: model size in memory before the refresh: 133.8 MB
2026-11-22T16:14:00Z F64-NE-api: refresh started, request 69060703-a2b8-4e5c-966e-a19728f4feb2
2026-11-22T16:29:43Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T16:29:43Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T16:30:32Z F64-NE-api: ExecutionMetrics event found
2026-11-22T16:30:51Z F64-NE-api: model size in memory right after the refresh: 133.8 MB
```
