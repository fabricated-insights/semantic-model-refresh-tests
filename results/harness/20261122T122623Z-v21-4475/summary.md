# Harness run 20261122T122623Z-v21-4475

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: c2681627-8b0c-41ec-8869-f0142422f9f5
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,460 MB, Power Query 3,275 MB, duration 2 min, CPU 250 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 76b5e160-987b-4230-9550-80328973b720, 2026-11-22T12:29:15.6 to 2026-11-22T12:31:19.92, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v21-pq-group-by on F64-NE-api data-1m-v1.
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 3,460 MB vs 1,704 MB (+1,756 MB), Power Query 3,275 MB vs 1,680 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 954 MB. The refresh may use the SKU maximum minus this: 24,646 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,112 MB: OVER (164%); F16 4,166 MB: fits (83%); F32 9,286 MB: fits (37%); F64 24,646 MB: fits (14%); PPU 101,446 MB: fits (3%); F2-csv 2,112 MB: OVER (164%); F2-sql 2,112 MB: OVER (164%); F64-NE 24,646 MB: fits (14%); F64-NE-csv 24,646 MB: fits (14%); F64-NE-api 24,646 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint        114.9     0.1       0
                                           Customer Stats.Customer Stats       TabularRefresh        110.7     2.4       0
                                           Customer Stats.Customer Stats           ExecuteSql         76.9     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         61.6    21.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         60.2    21.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         59.5    20.8 2349091
                                           Customer Stats.Customer Stats              Process         33.5     2.4       0
                                           Customer Stats.Customer Stats             ReadData         33.0     2.0  471482
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.4    12.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.3    11.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.2     2.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          4.9     0.8       0
```

## Log

```
2026-11-22T12:26:48Z run 20261122T122623Z-v21-4475: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T12:26:50Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T12:27:25Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (13 files)
2026-11-22T12:28:57Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T12:28:57Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T12:29:15Z F64-NE-api: model size in memory before the refresh: 954.5 MB
2026-11-22T12:29:15Z F64-NE-api: refresh started, request 76b5e160-987b-4230-9550-80328973b720
2026-11-22T12:31:26Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T12:31:26Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T12:34:03Z F64-NE-api: ExecutionMetrics event found
2026-11-22T12:34:05Z F64-NE-api: model size in memory right after the refresh: 118.6 MB
```
