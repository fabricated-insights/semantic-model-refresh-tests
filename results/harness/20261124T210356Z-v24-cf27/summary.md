# Harness run 20261124T210356Z-v24-cf27

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 4ed6dffe-d0aa-4787-b160-e8af4059ed2b
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 608 MB, Power Query 335 MB, duration 1 min, CPU 57 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 75c3b397-02c7-44d5-828b-cceb2b26c7bf, 2026-11-24T21:04:57.117 to 2026-11-24T21:05:38.053, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24-bidirectional on F64 data-1m-v1: refreshed, peak 609 MB (2026-11-24T20:37:15Z).
  - Peak change: -1 MB (-0.2%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 608 MB vs 667 MB (-59 MB), Power Query 335 MB vs 592 MB, model 73 MB vs 73 MB.
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (20%); F16 5,027 MB: fits (12%); F32 10,147 MB: fits (6%); F64 25,507 MB: fits (2%); PPU 102,307 MB: fits (1%); F2-csv 2,973 MB: fits (20%); F2-sql 2,973 MB: fits (20%); F64-NE 25,507 MB: fits (2%); F64-NE-csv 25,507 MB: fits (2%); F64-NE-api 25,507 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint         35.6     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         35.3    11.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         33.8    11.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         33.6    10.9 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.9     6.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.8     4.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.6     0.8       0
                                                                     Commit          2.3     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.4     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.3     0.8  104990
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          1.2     0.0       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          1.1     0.0       0
```

## Log

```
2026-11-24T21:04:25Z run 20261124T210356Z-v24-cf27: variant=v24-bidirectional data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T21:04:34Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T21:04:36Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T21:04:57Z F64: model size in memory before the refresh: 92.7 MB
2026-11-24T21:04:57Z F64: refresh started, request 75c3b397-02c7-44d5-828b-cceb2b26c7bf
2026-11-24T21:05:42Z F64: refresh refreshed (Completed) 
2026-11-24T21:05:42Z F64: monitoring database Monitoring KQL database
2026-11-24T21:08:19Z F64: ExecutionMetrics event found
2026-11-24T21:08:21Z F64: model size in memory right after the refresh: 92.7 MB
```
