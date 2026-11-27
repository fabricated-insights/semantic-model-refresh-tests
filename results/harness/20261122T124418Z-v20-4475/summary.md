# Harness run 20261122T124418Z-v20-4475

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 0608b31b-ba63-43e2-9869-7ab9f99caa40
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,098 MB, Power Query 4,888 MB, duration 9 min, CPU 817 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 7f785a3e-671c-4a34-af31-45b2c84e0744, 2026-11-22T12:47:14.56 to 2026-11-22T12:56:42.897, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v20-pq-sort on F64-NE-api data-1m-v1.
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 5,098 MB vs 1,704 MB (+3,394 MB), Power Query 4,888 MB vs 1,680 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (170%); F16 5,055 MB: OVER (101%); F32 10,175 MB: fits (50%); F64 25,535 MB: fits (20%); PPU 102,335 MB: fits (5%); F2-csv 3,001 MB: OVER (170%); F2-sql 3,001 MB: OVER (170%); F64-NE 25,535 MB: fits (20%); F64-NE-csv 25,535 MB: fits (20%); F64-NE-api 25,535 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        561.6     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        550.5    15.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        370.4    15.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        370.2    15.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        179.8     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.3     7.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.1     6.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.5     1.3       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          5.2     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc           ExecuteSql          4.9     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          4.7     0.5       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be           ExecuteSql          3.8     0.0       0
```

## Log

```
2026-11-22T12:44:53Z run 20261122T124418Z-v20-4475: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T12:44:56Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T12:45:14Z F64-NE-api: updated v20-pq-sort from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-22T12:46:46Z F64-NE-api: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T12:46:46Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T12:47:14Z F64-NE-api: model size in memory before the refresh: 65.3 MB
2026-11-22T12:47:14Z F64-NE-api: refresh started, request 7f785a3e-671c-4a34-af31-45b2c84e0744
2026-11-22T12:56:56Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T12:56:56Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T12:58:31Z F64-NE-api: ExecutionMetrics event found
2026-11-22T12:58:34Z F64-NE-api: model size in memory right after the refresh: 91.9 MB
```
