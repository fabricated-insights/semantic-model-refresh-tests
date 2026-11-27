# Harness run 20261124T220247Z-v24-cf27

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 9867dbf0-5fce-4e2c-9dc6-497a590551b1
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 667 MB, Power Query 411 MB, duration 1 min, CPU 54 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 5281cc59-f1e4-4d26-aba2-8be9e0e49b9b, 2026-11-24T22:05:31.46 to 2026-11-24T22:06:13.27, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24-bidirectional on F64 data-1m-v1: refreshed, peak 637 MB (2026-11-24T21:34:39Z).
  - Peak change: +30 MB (+4.7%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (22%); F16 5,027 MB: fits (13%); F32 10,147 MB: fits (7%); F64 25,507 MB: fits (3%); PPU 102,307 MB: fits (1%); F2-csv 2,973 MB: fits (22%); F2-sql 2,973 MB: fits (22%); F64-NE 25,507 MB: fits (3%); F64-NE-csv 25,507 MB: fits (3%); F64-NE-api 25,507 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint         37.8     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         33.6    10.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         33.1    10.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         32.8    10.6 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.9     5.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.8     4.8       0
                                                                                       Commit          2.4     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.5     0.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     0.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.2     0.8  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          0.8     0.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          0.5     0.0       0
```

## Log

```
2026-11-24T22:04:53Z run 20261124T220247Z-v24-cf27: variant=v24-bidirectional data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T22:05:02Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T22:05:04Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T22:05:31Z F64: model size in memory before the refresh: 92.7 MB
2026-11-24T22:05:31Z F64: refresh started, request 5281cc59-f1e4-4d26-aba2-8be9e0e49b9b
2026-11-24T22:06:17Z F64: refresh refreshed (Completed) 
2026-11-24T22:06:17Z F64: monitoring database Monitoring KQL database
2026-11-24T22:07:52Z F64: ExecutionMetrics event found
2026-11-24T22:07:54Z F64: model size in memory right after the refresh: 92.7 MB
```
