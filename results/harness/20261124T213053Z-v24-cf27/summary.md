# Harness run 20261124T213053Z-v24-cf27

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 02d2e3c1-1b2f-4aff-a5c7-dc7a8e62304f
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 637 MB, Power Query 396 MB, duration 1 min, CPU 55 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request cbaeb264-9092-4abe-9f53-8ac5cd2213b5, 2026-11-24T21:32:16.827 to 2026-11-24T21:33:01.477, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24-bidirectional on F64 data-1m-v1: refreshed, peak 664 MB (2026-11-24T21:03:33Z).
  - Peak change: -27 MB (-4.1%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (21%); F16 5,027 MB: fits (13%); F32 10,147 MB: fits (6%); F64 25,507 MB: fits (2%); PPU 102,307 MB: fits (1%); F2-csv 2,973 MB: fits (21%); F2-sql 2,973 MB: fits (21%); F64-NE 25,507 MB: fits (2%); F64-NE-csv 25,507 MB: fits (2%); F64-NE-api 25,507 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint         38.8     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         33.8    11.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         33.3    11.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         33.1    11.1 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.0     6.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.9     4.9       0
                                                                     Commit          2.5     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.7     0.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.4     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.3     0.8  104990
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          0.8     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          0.8     1.4       0
```

## Log

```
2026-11-24T21:31:44Z run 20261124T213053Z-v24-cf27: variant=v24-bidirectional data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T21:31:53Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T21:31:55Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T21:32:16Z F64: model size in memory before the refresh: 92.7 MB
2026-11-24T21:32:17Z F64: refresh started, request cbaeb264-9092-4abe-9f53-8ac5cd2213b5
2026-11-24T21:33:02Z F64: refresh refreshed (Completed) 
2026-11-24T21:33:02Z F64: monitoring database Monitoring KQL database
2026-11-24T21:34:37Z F64: ExecutionMetrics event found
2026-11-24T21:34:40Z F64: model size in memory right after the refresh: 92.7 MB
```
