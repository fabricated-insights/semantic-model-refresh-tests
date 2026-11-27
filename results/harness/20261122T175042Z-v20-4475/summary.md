# Harness run 20261122T175042Z-v20-4475

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 136a6601-2d76-4514-a3a5-a429a4526e0b
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,233 MB, Power Query 4,996 MB, duration 16 min, CPU 1,573 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request d961e1b1-b10d-47c7-b095-5ba13342269f, 2026-11-22T17:53:34.123 to 2026-11-22T18:09:51.8, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64-NE-api data-1m-v1: refreshed, peak 5,137 MB (2026-11-22T15:46:35Z).
  - Peak change: +96 MB (+1.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 5,233 MB vs 1,860 MB (+3,373 MB), Power Query 4,996 MB vs 1,844 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (174%); F16 5,055 MB: OVER (104%); F32 10,175 MB: fits (51%); F64 25,535 MB: fits (20%); PPU 102,335 MB: fits (5%); F2-csv 3,001 MB: OVER (174%); F2-sql 3,001 MB: OVER (174%); F64-NE 25,535 MB: fits (20%); F64-NE-csv 25,535 MB: fits (20%); F64-NE-api 25,535 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        970.6     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        946.8    19.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        745.0    19.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        744.7    19.6 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        201.4     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          8.7     1.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.4     8.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.2     7.2       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          6.8     0.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          6.7     0.7       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18           ExecuteSql          6.3     0.0       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          5.9     0.1       0
```

## Log

```
2026-11-22T17:51:19Z run 20261122T175042Z-v20-4475: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T17:51:25Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T17:51:44Z F64-NE-api: updated v20-pq-sort from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-22T17:53:16Z F64-NE-api: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T17:53:16Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T17:53:34Z F64-NE-api: model size in memory before the refresh: 65.3 MB
2026-11-22T17:53:34Z F64-NE-api: refresh started, request d961e1b1-b10d-47c7-b095-5ba13342269f
2026-11-22T18:10:16Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T18:10:17Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T18:12:53Z F64-NE-api: ExecutionMetrics event found
2026-11-22T18:12:56Z F64-NE-api: model size in memory right after the refresh: 91.9 MB
```
