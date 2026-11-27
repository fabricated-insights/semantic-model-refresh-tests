# Harness run 20261122T181329Z-v20-4475

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: b63623ba-ffaf-4607-8a97-93112e5dda54
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,199 MB, Power Query 4,955 MB, duration 15 min, CPU 1,415 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 9e9d8e0d-9973-4ccf-86f2-9962616e75b1, 2026-11-22T18:16:04.653 to 2026-11-22T18:31:11.327, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64-NE-api data-1m-v1: refreshed, peak 5,233 MB (2026-11-22T18:12:54Z).
  - Peak change: -34 MB (-0.6%).
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 5,199 MB vs 1,860 MB (+3,339 MB), Power Query 4,955 MB vs 1,844 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (175%); F16 5,028 MB: OVER (103%); F32 10,148 MB: fits (51%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (175%); F2-sql 2,974 MB: OVER (175%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        899.0     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        847.1    19.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        658.2    19.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        657.8    19.5 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        188.3     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.9     1.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.3     8.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.1     7.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          6.0     0.7       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          5.4     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          5.3     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          5.2     0.1       0
```

## Log

```
2026-11-22T18:14:03Z run 20261122T181329Z-v20-4475: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T18:14:05Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T18:14:15Z F64-NE-api: updated v20-pq-sort from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-22T18:15:47Z F64-NE-api: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T18:15:47Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T18:16:04Z F64-NE-api: model size in memory before the refresh: 91.9 MB
2026-11-22T18:16:04Z F64-NE-api: refresh started, request 9e9d8e0d-9973-4ccf-86f2-9962616e75b1
2026-11-22T18:31:17Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T18:31:17Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T18:33:54Z F64-NE-api: ExecutionMetrics event found
2026-11-22T18:33:56Z F64-NE-api: model size in memory right after the refresh: 91.9 MB
```
