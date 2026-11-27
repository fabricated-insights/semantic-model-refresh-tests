# Harness run 20261122T165236Z-v00-4475

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: a0355b03-ddc3-461f-9693-2f88cc77e9ef
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,860 MB, Power Query 1,844 MB, duration 1 min, CPU 98 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 3301464a-daab-48c9-9848-8e357fa5f914, 2026-11-22T16:55:13.41 to 2026-11-22T16:56:17.613, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-1m-v1: refreshed, peak 617 MB (2026-11-22T16:52:10Z).
  - Peak change: +1,243 MB (+201.5%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (63%); F16 5,027 MB: fits (37%); F32 10,147 MB: fits (18%); F64 25,507 MB: fits (7%); PPU 102,307 MB: fits (2%); F2-csv 2,973 MB: fits (63%); F2-sql 2,973 MB: fits (63%); F64-NE 25,507 MB: fits (7%); F64-NE-csv 25,507 MB: fits (7%); F64-NE-api 25,507 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint         57.8     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         57.2    18.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.2    18.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         55.8    18.2 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.2    11.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.0    10.0       0
                                                                                       Commit          4.7     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.6     1.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.5     1.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.4     1.6  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.9     0.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql          0.9     0.0       0
```

## Log

```
2026-11-22T16:53:11Z run 20261122T165236Z-v00-4475: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T16:53:13Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T16:53:24Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-22T16:54:55Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T16:54:55Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T16:55:13Z F64-NE-api: model size in memory before the refresh: 92.7 MB
2026-11-22T16:55:13Z F64-NE-api: refresh started, request 3301464a-daab-48c9-9848-8e357fa5f914
2026-11-22T16:56:23Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T16:56:24Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T16:57:59Z F64-NE-api: ExecutionMetrics event found
2026-11-22T16:58:17Z F64-NE-api: model size in memory right after the refresh: 92.7 MB
```
