# Harness run 20261122T115451Z-v99m-4475

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: b034a280-b2a4-49bf-819f-1a0edeaa8a41
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 756 MB, Power Query 418 MB, duration 1 min, CPU 135 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request 898e51c6-d01b-4eb0-a825-982430cafcbf, 2026-11-22T11:57:53.603 to 2026-11-22T11:59:16.08, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99m-baseline-pq on F64-NE-api data-1m-v1.
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 756 MB vs 1,704 MB (-948 MB), Power Query 418 MB vs 1,680 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 101 MB. The refresh may use the SKU maximum minus this: 25,499 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,965 MB: fits (26%); F16 5,019 MB: fits (15%); F32 10,139 MB: fits (7%); F64 25,499 MB: fits (3%); PPU 102,299 MB: fits (1%); F2-csv 2,965 MB: fits (26%); F2-sql 2,965 MB: fits (26%); F64-NE 25,499 MB: fits (3%); F64-NE-csv 25,499 MB: fits (3%); F64-NE-api 25,499 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint         72.3     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         64.2    21.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         58.6    21.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         58.2    21.6 2349091
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          8.1     2.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.0    10.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.7     7.7       0
                                                  Sales.Sales Line Label       TabularRefresh          5.8     5.5       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          5.7     0.7       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          5.4     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          5.3     0.0       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          5.0     0.2       0
```

## Log

```
2026-11-22T11:55:24Z run 20261122T115451Z-v99m-4475: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T11:55:27Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T11:56:02Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (16 files)
2026-11-22T11:57:34Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T11:57:34Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T11:57:53Z F64-NE-api: model size in memory before the refresh: 101.3 MB
2026-11-22T11:57:53Z F64-NE-api: refresh started, request 898e51c6-d01b-4eb0-a825-982430cafcbf
2026-11-22T11:59:34Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T11:59:34Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T12:01:09Z F64-NE-api: ExecutionMetrics event found
2026-11-22T12:01:11Z F64-NE-api: model size in memory right after the refresh: 136.1 MB
```
