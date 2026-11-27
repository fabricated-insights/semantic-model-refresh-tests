# Harness run 20261124T212613Z-v32-cf27

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 6f690824-ea90-4bcf-9bde-8f971a9ae71a
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 626 MB, Power Query 315 MB, duration 1 min, CPU 118 s, rows 24,570,331, model 221 MB (Backup step in SemanticModelLogs)
- Refresh request 71379710-2629-4ceb-b2c3-2d6b9608231c, 2026-11-24T21:27:20.537 to 2026-11-24T21:28:37.42, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on F64 data-1m-v1: refreshed, peak 630 MB (2026-11-24T20:57:23Z).
  - Peak change: -4 MB (-0.6%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 626 MB vs 667 MB (-41 MB), Power Query 315 MB vs 592 MB, model 221 MB vs 73 MB.
- Model size in memory when the full refresh started: 368 MB. The refresh may use the SKU maximum minus this: 25,232 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,698 MB: fits (23%); F16 4,752 MB: fits (13%); F32 9,872 MB: fits (6%); F64 25,232 MB: fits (2%); PPU 102,032 MB: fits (1%); F2-csv 2,698 MB: fits (23%); F2-sql 2,698 MB: fits (23%); F64-NE 25,232 MB: fits (2%); F64-NE-csv 25,232 MB: fits (2%); F64-NE-api 25,232 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint         62.2     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         55.7    21.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         52.9    21.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         52.6    21.1 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.2     8.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.9     5.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.0     2.0       0
                          Sales.Line Share Of Customer       TabularRefresh          3.6     2.4       0
                                     Sales.Order Total       TabularRefresh          2.9     2.0       0
                             Sales.Line Share Of Order       TabularRefresh          2.7     1.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          2.7     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.6     2.0       0
```

## Log

```
2026-11-24T21:26:52Z run 20261124T212613Z-v32-cf27: variant=v32-calc-columns-aggregate data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T21:27:01Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T21:27:02Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T21:27:20Z F64: model size in memory before the refresh: 367.9 MB
2026-11-24T21:27:20Z F64: refresh started, request 71379710-2629-4ceb-b2c3-2d6b9608231c
2026-11-24T21:29:01Z F64: refresh refreshed (Completed) 
2026-11-24T21:29:01Z F64: monitoring database Monitoring KQL database
2026-11-24T21:29:50Z F64: ExecutionMetrics event found
2026-11-24T21:30:24Z F64: model size in memory right after the refresh: 367.9 MB
```
