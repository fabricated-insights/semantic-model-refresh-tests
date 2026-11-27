# Harness run 20261122T183446Z-v99o-4475

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 6b888f6d-6d60-41e0-aad8-84def2f00ec2
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,215 MB, Power Query 4,917 MB, duration 14 min, CPU 1,368 s, rows 21,583,972, model 100 MB (Backup step in SemanticModelLogs)
- Refresh request da7da6d2-d368-441f-b0c4-1b2f66e9c8c1, 2026-11-22T18:38:20.07 to 2026-11-22T18:52:44.153, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99o-sorts on F64-NE-api data-1m-v1: refreshed, peak 5,226 MB (2026-11-22T16:30:49Z).
  - Peak change: -11 MB (-0.2%).
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 5,215 MB vs 1,860 MB (+3,355 MB), Power Query 4,917 MB vs 1,844 MB, model 100 MB vs 73 MB.
- Model size in memory when the full refresh started: 99 MB. The refresh may use the SKU maximum minus this: 25,501 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,967 MB: OVER (176%); F16 5,021 MB: OVER (104%); F32 10,141 MB: fits (51%); F64 25,501 MB: fits (20%); PPU 102,301 MB: fits (5%); F2-csv 2,967 MB: OVER (176%); F2-sql 2,967 MB: OVER (176%); F64-NE 25,501 MB: fits (20%); F64-NE-csv 25,501 MB: fits (20%); F64-NE-api 25,501 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        854.2     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        830.3    19.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        653.2    19.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        652.9    18.9 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        176.7     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.3     1.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.9     7.9       0
                                                  Sales.Sales Line Label       TabularRefresh          5.9     5.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.6     5.6       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          5.5     0.7       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          4.8     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          4.8     0.1       0
```

## Log

```
2026-11-22T18:35:30Z run 20261122T183446Z-v99o-4475: variant=v99o-sorts data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T18:35:32Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T18:36:08Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (16 files)
2026-11-22T18:37:39Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T18:37:40Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T18:38:19Z F64-NE-api: model size in memory before the refresh: 99.0 MB
2026-11-22T18:38:20Z F64-NE-api: refresh started, request da7da6d2-d368-441f-b0c4-1b2f66e9c8c1
2026-11-22T18:53:02Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T18:53:02Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T18:54:38Z F64-NE-api: ExecutionMetrics event found
2026-11-22T18:55:12Z F64-NE-api: model size in memory right after the refresh: 133.8 MB
```
