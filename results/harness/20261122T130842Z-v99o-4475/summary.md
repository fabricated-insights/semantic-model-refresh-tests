# Harness run 20261122T130842Z-v99o-4475

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: affbdb95-2ca5-4cb9-a4ac-fccb078fa9ba
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,377 MB, Power Query 5,031 MB, duration 14 min, CPU 1,341 s, rows 21,583,972, model 100 MB (Backup step in SemanticModelLogs)
- Refresh request 90874c71-4b6c-49d9-814a-1e0be645437b, 2026-11-22T13:13:54.44 to 2026-11-22T13:28:26.31, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99o-sorts on F64-NE-api data-1m-v1.
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 5,377 MB vs 1,704 MB (+3,673 MB), Power Query 5,031 MB vs 1,680 MB, model 100 MB vs 73 MB.
- Model size in memory when the full refresh started: 99 MB. The refresh may use the SKU maximum minus this: 25,501 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,967 MB: OVER (181%); F16 5,021 MB: OVER (107%); F32 10,141 MB: fits (53%); F64 25,501 MB: fits (21%); PPU 102,301 MB: fits (5%); F2-csv 2,967 MB: OVER (181%); F2-sql 2,967 MB: OVER (181%); F64-NE 25,501 MB: fits (21%); F64-NE-csv 25,501 MB: fits (21%); F64-NE-api 25,501 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        863.8     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        817.8    21.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        588.6    21.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        588.2    21.4 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        228.8     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.4     1.9       0
                                                  Sales.Sales Line Label       TabularRefresh          5.9     5.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.3     7.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.0     5.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          4.3     0.7       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          3.8     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          3.7     0.1       0
```

## Log

```
2026-11-22T13:10:59Z run 20261122T130842Z-v99o-4475: variant=v99o-sorts data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T13:11:02Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T13:11:37Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (16 files)
2026-11-22T13:13:09Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T13:13:09Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T13:13:54Z F64-NE-api: model size in memory before the refresh: 99.0 MB
2026-11-22T13:13:54Z F64-NE-api: refresh started, request 90874c71-4b6c-49d9-814a-1e0be645437b
2026-11-22T13:28:36Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T13:28:37Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T13:30:12Z F64-NE-api: ExecutionMetrics event found
2026-11-22T13:30:14Z F64-NE-api: model size in memory right after the refresh: 133.8 MB
```
