# Harness run 20261124T215117Z-v32-cf27

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 14871b00-1c97-44c4-8a87-922ef4b4ccea
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 740 MB, Power Query 397 MB, duration 1 min, CPU 108 s, rows 24,570,331, model 221 MB (Backup step in SemanticModelLogs)
- Refresh request 5bf63e0e-7166-4097-b8d9-e9506173b620, 2026-11-24T21:52:26.007 to 2026-11-24T21:53:56.833, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on F64 data-1m-v1: refreshed, peak 717 MB (2026-11-24T21:25:27Z).
  - Peak change: +23 MB (+3.2%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 368 MB. The refresh may use the SKU maximum minus this: 25,232 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,698 MB: fits (27%); F16 4,752 MB: fits (16%); F32 9,872 MB: fits (7%); F64 25,232 MB: fits (3%); PPU 102,032 MB: fits (1%); F2-csv 2,698 MB: fits (27%); F2-sql 2,698 MB: fits (27%); F64-NE 25,232 MB: fits (3%); F64-NE-csv 25,232 MB: fits (3%); F64-NE-api 25,232 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint         77.8     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         52.7    21.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         52.0    21.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         51.7    21.2 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.2     8.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.9     5.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.0     1.6       0
                          Sales.Line Share Of Customer       TabularRefresh          2.9     2.0       0
                             Sales.Line Share Of Order       TabularRefresh          2.4     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.2     1.6       0
                                     Sales.Order Total       TabularRefresh          2.2     1.4       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.1     1.5  104990
```

## Log

```
2026-11-24T21:51:54Z run 20261124T215117Z-v32-cf27: variant=v32-calc-columns-aggregate data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T21:52:03Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T21:52:05Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T21:52:25Z F64: model size in memory before the refresh: 367.9 MB
2026-11-24T21:52:26Z F64: refresh started, request 5bf63e0e-7166-4097-b8d9-e9506173b620
2026-11-24T21:54:06Z F64: refresh refreshed (Completed) 
2026-11-24T21:54:06Z F64: monitoring database Monitoring KQL database
2026-11-24T21:55:42Z F64: ExecutionMetrics event found
2026-11-24T21:56:17Z F64: model size in memory right after the refresh: 367.9 MB
```
