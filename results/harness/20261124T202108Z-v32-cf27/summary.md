# Harness run 20261124T202108Z-v32-cf27

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: c0f0c87b-838f-417c-8be4-406aec0933f3
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 695 MB, Power Query 591 MB, duration 1 min, CPU 119 s, rows 24,570,331, model 221 MB (Backup step in SemanticModelLogs)
- Refresh request 920cd65d-6c0c-46d1-8642-53bc2b021310, 2026-11-24T20:22:19.837 to 2026-11-24T20:23:35.197, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on F64 data-1m-v1: refreshed, peak 803 MB (2026-11-20T13:23:51Z).
  - Peak change: -108 MB (-13.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 695 MB vs 667 MB (+28 MB), Power Query 591 MB vs 592 MB, model 221 MB vs 73 MB.
- Model size in memory when the full refresh started: 368 MB. The refresh may use the SKU maximum minus this: 25,232 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,698 MB: fits (26%); F16 4,752 MB: fits (15%); F32 9,872 MB: fits (7%); F64 25,232 MB: fits (3%); PPU 102,032 MB: fits (1%); F2-csv 2,698 MB: fits (26%); F2-sql 2,698 MB: fits (26%); F64-NE 25,232 MB: fits (3%); F64-NE-csv 25,232 MB: fits (3%); F64-NE-api 25,232 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint         62.0     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         55.5    20.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         52.4    20.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         52.2    20.6 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.1     8.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.8     5.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.5     2.1       0
                                            Sales.Line Share Of Customer       TabularRefresh          3.5     2.3       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.4     0.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          3.0     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.9     2.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.8     2.0  104990
```

## Log

```
2026-11-24T20:21:47Z run 20261124T202108Z-v32-cf27: variant=v32-calc-columns-aggregate data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T20:21:57Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T20:21:59Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T20:22:19Z F64: model size in memory before the refresh: 367.9 MB
2026-11-24T20:22:19Z F64: refresh started, request 920cd65d-6c0c-46d1-8642-53bc2b021310
2026-11-24T20:24:00Z F64: refresh refreshed (Completed) 
2026-11-24T20:24:00Z F64: monitoring database Monitoring KQL database
2026-11-24T20:24:49Z F64: ExecutionMetrics event found
2026-11-24T20:25:23Z F64: model size in memory right after the refresh: 367.9 MB
```
