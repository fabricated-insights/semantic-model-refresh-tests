# Harness run 20261122T192250Z-v22-4475

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: aaf63953-a3dd-4a81-b009-f120a29ae7bb
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 913 MB, Power Query 899 MB, duration 1 min, CPU 118 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request 39f514c8-7420-46c5-ba50-a078f096c3e4, 2026-11-22T19:25:26.547 to 2026-11-22T19:26:43.12, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-1m-v1: refreshed, peak 816 MB (2026-11-22T19:22:27Z).
  - Peak change: +97 MB (+11.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 913 MB vs 1,860 MB (-947 MB), Power Query 899 MB vs 1,844 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 133 MB. The refresh may use the SKU maximum minus this: 25,467 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,933 MB: fits (31%); F16 4,987 MB: fits (18%); F32 10,107 MB: fits (9%); F64 25,467 MB: fits (4%); PPU 102,267 MB: fits (1%); F2-csv 2,933 MB: fits (31%); F2-sql 2,933 MB: fits (31%); F64-NE 25,467 MB: fits (4%); F64-NE-csv 25,467 MB: fits (4%); F64-NE-api 25,467 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         66.4     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         58.5    21.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.5    21.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         56.1    21.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.2     9.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.0     7.0       0
                                                  Sales.Sales Line Label       TabularRefresh          5.4     5.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.1     1.9       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          2.8     0.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.7     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.6     1.8  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.4     0.8       0
```

## Log

```
2026-11-22T19:23:16Z run 20261122T192250Z-v22-4475: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T19:23:19Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T19:23:37Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-22T19:25:08Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T19:25:08Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T19:25:26Z F64-NE-api: model size in memory before the refresh: 132.6 MB
2026-11-22T19:25:26Z F64-NE-api: refresh started, request 39f514c8-7420-46c5-ba50-a078f096c3e4
2026-11-22T19:27:07Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T19:27:07Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T19:28:42Z F64-NE-api: ExecutionMetrics event found
2026-11-22T19:28:44Z F64-NE-api: model size in memory right after the refresh: 132.6 MB
```
