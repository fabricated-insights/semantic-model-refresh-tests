# Harness run 20261124T215659Z-v32-cf27

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 39a2a863-395d-4500-b8b0-24abbf474ff9
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 628 MB, Power Query 272 MB, duration 1 min, CPU 119 s, rows 24,570,331, model 221 MB (Backup step in SemanticModelLogs)
- Refresh request 73bfe733-41b0-4290-b008-58aec267aa59, 2026-11-24T21:59:05.313 to 2026-11-24T22:00:20.917, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on F64 data-1m-v1: refreshed, peak 626 MB (2026-11-24T21:30:24Z).
  - Peak change: +2 MB (+0.3%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 628 MB vs 667 MB (-39 MB), Power Query 272 MB vs 592 MB, model 221 MB vs 73 MB.
- Model size in memory when the full refresh started: 368 MB. The refresh may use the SKU maximum minus this: 25,232 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,698 MB: fits (23%); F16 4,752 MB: fits (13%); F32 9,872 MB: fits (6%); F64 25,232 MB: fits (2%); PPU 102,032 MB: fits (1%); F2-csv 2,698 MB: fits (23%); F2-sql 2,698 MB: fits (23%); F64-NE 25,232 MB: fits (2%); F64-NE-csv 25,232 MB: fits (2%); F64-NE-api 25,232 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint         62.6     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         55.7    21.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         53.0    21.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         52.8    21.2 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.5     8.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.2     6.2       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.6     1.8       0
                          Sales.Line Share Of Customer       TabularRefresh          3.3     2.3       0
                                     Sales.Order Total       TabularRefresh          2.6     1.9       0
                             Sales.Line Share Of Order       TabularRefresh          2.6     1.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          2.6     0.0       0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          2.4     0.1       0
```

## Log

```
2026-11-24T21:58:30Z run 20261124T215659Z-v32-cf27: variant=v32-calc-columns-aggregate data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T21:58:39Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T21:58:41Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T21:59:05Z F64: model size in memory before the refresh: 367.9 MB
2026-11-24T21:59:05Z F64: refresh started, request 73bfe733-41b0-4290-b008-58aec267aa59
2026-11-24T22:00:46Z F64: refresh refreshed (Completed) 
2026-11-24T22:00:46Z F64: monitoring database Monitoring KQL database
2026-11-24T22:02:20Z F64: ExecutionMetrics event found
2026-11-24T22:02:23Z F64: model size in memory right after the refresh: 367.9 MB
```
