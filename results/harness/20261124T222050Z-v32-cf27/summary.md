# Harness run 20261124T222050Z-v32-cf27

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 31f9d01c-f414-4c45-8585-208500307f23
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 723 MB, Power Query 397 MB, duration 1 min, CPU 108 s, rows 24,570,331, model 221 MB (Backup step in SemanticModelLogs)
- Refresh request 1e92bbfc-569c-4ec1-9f4a-0e749406a53a, 2026-11-24T22:22:22.067 to 2026-11-24T22:23:52.673, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on F64 data-1m-v1: refreshed, peak 740 MB (2026-11-24T21:56:16Z).
  - Peak change: -17 MB (-2.3%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 368 MB. The refresh may use the SKU maximum minus this: 25,232 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,698 MB: fits (27%); F16 4,752 MB: fits (15%); F32 9,872 MB: fits (7%); F64 25,232 MB: fits (3%); PPU 102,032 MB: fits (1%); F2-csv 2,698 MB: fits (27%); F2-sql 2,698 MB: fits (27%); F64-NE 25,232 MB: fits (3%); F64-NE-csv 25,232 MB: fits (3%); F64-NE-api 25,232 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint         78.5     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         53.7    20.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         53.0    20.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         52.7    20.4 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.1     8.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.8     5.8       0
                          Sales.Line Share Of Customer       TabularRefresh          3.1     2.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.7     1.7       0
                             Sales.Line Share Of Order       TabularRefresh          2.5     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.2     1.7       0
                                     Sales.Order Total       TabularRefresh          2.1     1.3       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.1     1.6  104990
```

## Log

```
2026-11-24T22:21:51Z run 20261124T222050Z-v32-cf27: variant=v32-calc-columns-aggregate data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T22:21:59Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T22:22:01Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T22:22:21Z F64: model size in memory before the refresh: 367.9 MB
2026-11-24T22:22:22Z F64: refresh started, request 1e92bbfc-569c-4ec1-9f4a-0e749406a53a
2026-11-24T22:24:02Z F64: refresh refreshed (Completed) 
2026-11-24T22:24:02Z F64: monitoring database Monitoring KQL database
2026-11-24T22:26:39Z F64: ExecutionMetrics event found
2026-11-24T22:26:41Z F64: model size in memory right after the refresh: 367.9 MB
```
