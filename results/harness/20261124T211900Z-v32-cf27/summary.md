# Harness run 20261124T211900Z-v32-cf27

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: ab718d48-655c-48cf-9351-6315f2bde21a
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 717 MB, Power Query 399 MB, duration 1 min, CPU 111 s, rows 24,570,331, model 221 MB (Backup step in SemanticModelLogs)
- Refresh request e8ea2529-d236-44f4-9360-799232952522, 2026-11-24T21:21:53.993 to 2026-11-24T21:23:28.033, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on F64 data-1m-v1: refreshed, peak 714 MB (2026-11-24T20:52:32Z).
  - Peak change: +3 MB (+0.4%).
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 368 MB. The refresh may use the SKU maximum minus this: 25,232 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,698 MB: fits (27%); F16 4,752 MB: fits (15%); F32 9,872 MB: fits (7%); F64 25,232 MB: fits (3%); PPU 102,032 MB: fits (1%); F2-csv 2,698 MB: fits (27%); F2-sql 2,698 MB: fits (27%); F64-NE 25,232 MB: fits (3%); F64-NE-csv 25,232 MB: fits (3%); F64-NE-api 25,232 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint         79.4     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         54.6    22.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         53.8    22.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         53.6    22.0 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.5     8.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.2     6.2       0
                          Sales.Line Share Of Customer       TabularRefresh          3.0     2.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.6     1.6       0
                             Sales.Line Share Of Order       TabularRefresh          2.5     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.3     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.2     1.5  104990
                                     Sales.Order Total       TabularRefresh          2.1     1.4       0
```

## Log

```
2026-11-24T21:21:15Z run 20261124T211900Z-v32-cf27: variant=v32-calc-columns-aggregate data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T21:21:24Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T21:21:26Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T21:21:53Z F64: model size in memory before the refresh: 367.9 MB
2026-11-24T21:21:54Z F64: refresh started, request e8ea2529-d236-44f4-9360-799232952522
2026-11-24T21:23:34Z F64: refresh refreshed (Completed) 
2026-11-24T21:23:34Z F64: monitoring database Monitoring KQL database
2026-11-24T21:25:09Z F64: ExecutionMetrics event found
2026-11-24T21:25:28Z F64: model size in memory right after the refresh: 367.9 MB
```
