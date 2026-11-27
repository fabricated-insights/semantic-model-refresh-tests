# Harness run 20261124T220829Z-v24-cf27

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: c45fde02-2ecf-466d-a7c6-8738df7f5407
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 767 MB, Power Query 748 MB, duration 1 min, CPU 54 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request d4c9950c-3b1a-4d93-9c4f-a5f341e482fa, 2026-11-24T22:09:39.03 to 2026-11-24T22:10:17.383, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24-bidirectional on F64 data-1m-v1: refreshed, peak 634 MB (2026-11-24T21:40:35Z).
  - Peak change: +133 MB (+21.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 767 MB vs 667 MB (+100 MB), Power Query 748 MB vs 592 MB, model 73 MB vs 73 MB.
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (26%); F16 5,027 MB: fits (15%); F32 10,147 MB: fits (8%); F64 25,507 MB: fits (3%); PPU 102,307 MB: fits (1%); F2-csv 2,973 MB: fits (26%); F2-sql 2,973 MB: fits (26%); F64-NE 25,507 MB: fits (3%); F64-NE-csv 25,507 MB: fits (3%); F64-NE-api 25,507 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint         34.0     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         33.7    10.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         32.6    10.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         32.3    10.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.6     5.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.5     4.5       0
                                                                                       Commit          2.5     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.8     0.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.3     0.8  104990
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     0.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          1.0     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          0.7     0.3       0
```

## Log

```
2026-11-24T22:09:08Z run 20261124T220829Z-v24-cf27: variant=v24-bidirectional data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T22:09:17Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T22:09:18Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T22:09:38Z F64: model size in memory before the refresh: 92.7 MB
2026-11-24T22:09:39Z F64: refresh started, request d4c9950c-3b1a-4d93-9c4f-a5f341e482fa
2026-11-24T22:10:24Z F64: refresh refreshed (Completed) 
2026-11-24T22:10:24Z F64: monitoring database Monitoring KQL database
2026-11-24T22:11:59Z F64: ExecutionMetrics event found
2026-11-24T22:12:02Z F64: model size in memory right after the refresh: 92.7 MB
```
