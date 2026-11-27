# Harness run 20261122T163126Z-v22-4475

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: f044407e-27fe-425d-afaa-21d1aad8fc6c
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 751 MB, Power Query 551 MB, duration 1 min, CPU 121 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request 85e8be98-3593-4334-90be-cb4ab0bbf9ac, 2026-11-22T16:34:29.73 to 2026-11-22T16:35:44.45, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-1m-v1: refreshed, peak 1,853 MB (2026-11-22T14:06:23Z).
  - Peak change: -1,102 MB (-59.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 751 MB vs 1,611 MB (-860 MB), Power Query 551 MB vs 1,592 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 98 MB. The refresh may use the SKU maximum minus this: 25,502 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,968 MB: fits (25%); F16 5,022 MB: fits (15%); F32 10,142 MB: fits (7%); F64 25,502 MB: fits (3%); PPU 102,302 MB: fits (1%); F2-csv 2,968 MB: fits (25%); F2-sql 2,968 MB: fits (25%); F64-NE 25,502 MB: fits (3%); F64-NE-csv 25,502 MB: fits (3%); F64-NE-api 25,502 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         66.3     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         58.9    20.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         53.9    20.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         53.6    19.9 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.2     9.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          8.0     8.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.4     1.6       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          5.5     0.7       0
                                                  Sales.Sales Line Label       TabularRefresh          5.1     5.0       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          4.9     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          4.8     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          4.8     0.2       0
```

## Log

```
2026-11-22T16:32:02Z run 20261122T163126Z-v22-4475: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T16:32:05Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T16:32:40Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-22T16:34:11Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T16:34:11Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T16:34:29Z F64-NE-api: model size in memory before the refresh: 97.8 MB
2026-11-22T16:34:29Z F64-NE-api: refresh started, request 85e8be98-3593-4334-90be-cb4ab0bbf9ac
2026-11-22T16:36:10Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T16:36:10Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T16:36:59Z F64-NE-api: ExecutionMetrics event found
2026-11-22T16:37:01Z F64-NE-api: model size in memory right after the refresh: 132.6 MB
```
