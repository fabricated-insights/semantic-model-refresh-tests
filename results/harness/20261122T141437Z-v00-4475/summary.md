# Harness run 20261122T141437Z-v00-4475

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 2a35b68b-9f00-4846-9d86-a82c819178db
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,611 MB, Power Query 1,592 MB, duration 1 min, CPU 103 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request bde5dcb0-0aae-4363-8140-954347a75bd1, 2026-11-22T14:19:01.74 to 2026-11-22T14:20:10.59, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-1m-v1: refreshed, peak 967 MB (2026-11-22T14:13:56Z).
  - Peak change: +644 MB (+66.6%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (54%); F16 5,027 MB: fits (32%); F32 10,147 MB: fits (16%); F64 25,507 MB: fits (6%); PPU 102,307 MB: fits (2%); F2-csv 2,973 MB: fits (54%); F2-sql 2,973 MB: fits (54%); F64-NE 25,507 MB: fits (6%); F64-NE-csv 25,507 MB: fits (6%); F64-NE-api 25,507 MB: fits (6%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint         60.5     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         59.7    19.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         58.1    19.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         57.4    18.9 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.5    12.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.3    11.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.8     1.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.7     1.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.6     1.5  104990
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          2.6     0.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.1     0.7       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18           ExecuteSql          2.0     0.0       0
```

## Log

```
2026-11-22T14:16:50Z run 20261122T141437Z-v00-4475: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T14:16:53Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T14:17:03Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-22T14:18:34Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T14:18:34Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T14:19:01Z F64-NE-api: model size in memory before the refresh: 92.7 MB
2026-11-22T14:19:01Z F64-NE-api: refresh started, request bde5dcb0-0aae-4363-8140-954347a75bd1
2026-11-22T14:20:12Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T14:20:12Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T14:22:48Z F64-NE-api: ExecutionMetrics event found
2026-11-22T14:22:51Z F64-NE-api: model size in memory right after the refresh: 92.7 MB
```
