# Harness run 20261124T202555Z-v24-cf27

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: b531b657-f0de-4dcb-89d8-004694b4f82a
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 658 MB, Power Query 397 MB, duration 1 min, CPU 55 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 0642d092-f9a4-4076-b19d-ad145c07b5cf, 2026-11-24T20:27:08.037 to 2026-11-24T20:27:51.487, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24-bidirectional on F64 data-1m-v1: refreshed, peak 661 MB (2026-11-24T19:55:44Z).
  - Peak change: -3 MB (-0.5%).
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (22%); F16 5,027 MB: fits (13%); F32 10,147 MB: fits (6%); F64 25,507 MB: fits (3%); PPU 102,307 MB: fits (1%); F2-csv 2,973 MB: fits (22%); F2-sql 2,973 MB: fits (22%); F64-NE 25,507 MB: fits (3%); F64-NE-csv 25,507 MB: fits (3%); F64-NE-api 25,507 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint         39.0     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         34.2    11.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         33.7    11.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         33.5    11.1 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.9     5.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.8     4.8       0
                                                                     Commit          2.5     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.6     0.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     0.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.2     0.6  104990
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          1.0     0.1       0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b           ExecuteSql          0.8     0.0       0
```

## Log

```
2026-11-24T20:26:34Z run 20261124T202555Z-v24-cf27: variant=v24-bidirectional data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T20:26:45Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T20:26:47Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T20:27:07Z F64: model size in memory before the refresh: 92.7 MB
2026-11-24T20:27:08Z F64: refresh started, request 0642d092-f9a4-4076-b19d-ad145c07b5cf
2026-11-24T20:27:53Z F64: refresh refreshed (Completed) 
2026-11-24T20:27:53Z F64: monitoring database Monitoring KQL database
2026-11-24T20:30:30Z F64: ExecutionMetrics event found
2026-11-24T20:30:32Z F64: model size in memory right after the refresh: 92.7 MB
```
