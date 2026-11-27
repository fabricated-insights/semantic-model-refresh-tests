# Harness run 20261122T133101Z-v99o-4475

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: c3100e93-0775-4922-bcfa-2d79d4df3191
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,247 MB, Power Query 4,907 MB, duration 13 min, CPU 1,234 s, rows 21,583,972, model 100 MB (Backup step in SemanticModelLogs)
- Refresh request 0a6799a6-562a-48b8-bf3d-ed82461333f5, 2026-11-22T13:36:31.177 to 2026-11-22T13:49:56.547, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99o-sorts on F64-NE-api data-1m-v1: refreshed, peak 5,377 MB (2026-11-22T13:30:13Z).
  - Peak change: -130 MB (-2.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 5,247 MB vs 1,704 MB (+3,543 MB), Power Query 4,907 MB vs 1,680 MB, model 100 MB vs 73 MB.
- Model size in memory when the full refresh started: 134 MB. The refresh may use the SKU maximum minus this: 25,466 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,932 MB: OVER (179%); F16 4,986 MB: OVER (105%); F32 10,106 MB: fits (52%); F64 25,466 MB: fits (21%); PPU 102,266 MB: fits (5%); F2-csv 2,932 MB: OVER (179%); F2-sql 2,932 MB: OVER (179%); F64-NE 25,466 MB: fits (21%); F64-NE-csv 25,466 MB: fits (21%); F64-NE-api 25,466 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        795.3     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        778.3    21.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        571.8    21.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        571.4    20.9 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        206.2     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.7     1.9       0
                                                  Sales.Sales Line Label       TabularRefresh          5.7     5.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.5     7.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.3     5.3       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          4.6     0.7       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be           ExecuteSql          3.5     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.3     1.8       0
```

## Log

```
2026-11-22T13:33:50Z run 20261122T133101Z-v99o-4475: variant=v99o-sorts data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T13:33:53Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T13:34:12Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-22T13:35:44Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T13:35:44Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T13:36:30Z F64-NE-api: model size in memory before the refresh: 133.8 MB
2026-11-22T13:36:31Z F64-NE-api: refresh started, request 0a6799a6-562a-48b8-bf3d-ed82461333f5
2026-11-22T13:50:13Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T13:50:13Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T13:50:32Z F64-NE-api: ExecutionMetrics event found
2026-11-22T13:50:50Z F64-NE-api: model size in memory right after the refresh: 133.8 MB
```
