# Harness run 20261124T205754Z-v24-cf27

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: b4e5b05b-e780-4c81-b637-792a328b4f58
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 664 MB, Power Query 397 MB, duration 1 min, CPU 55 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 2d618771-5495-429b-943d-056e700b9337, 2026-11-24T21:01:11.363 to 2026-11-24T21:01:54.15, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24-bidirectional on F64 data-1m-v1: refreshed, peak 658 MB (2026-11-24T20:30:31Z).
  - Peak change: +6 MB (+0.9%).
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (22%); F16 5,027 MB: fits (13%); F32 10,147 MB: fits (7%); F64 25,507 MB: fits (3%); PPU 102,307 MB: fits (1%); F2-csv 2,973 MB: fits (22%); F2-sql 2,973 MB: fits (22%); F64-NE 25,507 MB: fits (3%); F64-NE-csv 25,507 MB: fits (3%); F64-NE-api 25,507 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint         38.5     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         33.8    10.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         33.3    10.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         33.1    10.7 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.8     5.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.6     4.6       0
                                                                     Commit          2.3     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.6     1.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.3     0.9  104990
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     1.0       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          0.9     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          0.7     1.4       0
```

## Log

```
2026-11-24T21:00:31Z run 20261124T205754Z-v24-cf27: variant=v24-bidirectional data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T21:00:39Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T21:00:41Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T21:01:11Z F64: model size in memory before the refresh: 92.7 MB
2026-11-24T21:01:11Z F64: refresh started, request 2d618771-5495-429b-943d-056e700b9337
2026-11-24T21:01:56Z F64: refresh refreshed (Completed) 
2026-11-24T21:01:57Z F64: monitoring database Monitoring KQL database
2026-11-24T21:03:32Z F64: ExecutionMetrics event found
2026-11-24T21:03:33Z F64: model size in memory right after the refresh: 92.7 MB
```
