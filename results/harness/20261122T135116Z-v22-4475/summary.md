# Harness run 20261122T135116Z-v22-4475

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: daafe599-31b2-4ae5-a256-e7ca0e0c391f
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 751 MB, Power Query 571 MB, duration 1 min, CPU 132 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request 08b98068-7ffc-4546-a402-679c023048c1, 2026-11-22T13:56:02.507 to 2026-11-22T13:57:21.627, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v22-dax-calc-columns on F64-NE-api data-1m-v1.
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 751 MB vs 1,704 MB (-953 MB), Power Query 571 MB vs 1,680 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 1,036 MB. The refresh may use the SKU maximum minus this: 24,564 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,030 MB: fits (37%); F16 4,084 MB: fits (18%); F32 9,204 MB: fits (8%); F64 24,564 MB: fits (3%); PPU 101,364 MB: fits (1%); F2-csv 2,030 MB: fits (37%); F2-sql 2,030 MB: fits (37%); F64-NE 24,564 MB: fits (3%); F64-NE-csv 24,564 MB: fits (3%); F64-NE-api 24,564 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         69.5     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         61.4    24.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.0    24.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         55.6    24.0 2349091
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          8.0     1.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.2     9.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.0     7.0       0
                                                  Sales.Sales Line Label       TabularRefresh          6.1     5.8       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          5.8     0.7       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          5.3     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          5.3     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          5.2     0.1       0
```

## Log

```
2026-11-22T13:53:30Z run 20261122T135116Z-v22-4475: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T13:53:32Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T13:54:07Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-22T13:55:39Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T13:55:39Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T13:56:02Z F64-NE-api: model size in memory before the refresh: 1036.0 MB
2026-11-22T13:56:02Z F64-NE-api: refresh started, request 08b98068-7ffc-4546-a402-679c023048c1
2026-11-22T13:57:43Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T13:57:43Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T13:59:18Z F64-NE-api: ExecutionMetrics event found
2026-11-22T13:59:20Z F64-NE-api: model size in memory right after the refresh: 132.6 MB
```
