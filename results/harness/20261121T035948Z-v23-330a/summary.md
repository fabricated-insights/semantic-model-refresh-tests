# Harness run 20261121T035948Z-v23-330a

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: e3bc70f8-887e-4860-8231-c7370c1d3753
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 13,061 MB, Power Query 1,419 MB, duration 8 min, CPU 854 s, rows 75,922,895, model 1,380 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 1809f260-1bc0-4e1b-bb51-d84f437b3a09, 2026-11-21T04:02:33.26 to 2026-11-21T04:11:07.06, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64 data-10m-v1: refreshed, peak 13,062 MB (2026-11-20T21:32:51Z).
  - Peak change: -1 MB (-0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 13,061 MB vs 1,842 MB (+11,219 MB), Power Query 1,419 MB vs 1,706 MB, model 1,380 MB vs 700 MB.
- Model size in memory when the full refresh started: 1,379 MB. The refresh may use the SKU maximum minus this: 24,221 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,687 MB: OVER (774%); F16 3,741 MB: OVER (349%); F32 8,861 MB: OVER (147%); F64 24,221 MB: fits (54%); PPU 101,021 MB: fits (13%); F2-csv 1,687 MB: OVER (774%); F2-sql 1,687 MB: OVER (774%); F64-NE 24,221 MB: fits (54%); F64-NE-csv 24,221 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  247f4e17-b0ab-46b0-9657-92e852883e58 TabularSequencePoint        477.3     1.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        365.2   110.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        358.7   110.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        357.5   110.9 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        102.4    83.9        0
                                 Sales Copy.Sales Copy              Process         70.8    67.6        0
                                 Sales Copy.Sales Copy             ReadData         67.8    67.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         65.7    74.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         64.4    64.4        0
                           Sales Summary.Sales Summary       TabularRefresh         61.4    41.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         25.2    13.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         22.7    13.5        0
```

## Log

```
2026-11-21T04:01:55Z run 20261121T035948Z-v23-330a: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T04:02:07Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T04:02:08Z F64: v23-dax-calc-tables is 247f4e17-b0ab-46b0-9657-92e852883e58, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T04:02:33Z F64: model size in memory before the refresh: 1379.2 MB
2026-11-21T04:02:33Z F64: refresh started, request 1809f260-1bc0-4e1b-bb51-d84f437b3a09
2026-11-21T04:11:15Z F64: refresh refreshed (Completed) 
2026-11-21T04:11:15Z F64: monitoring database Monitoring KQL database
2026-11-21T04:12:04Z F64: ExecutionMetrics event found
2026-11-21T04:14:14Z F64: model size in memory right after the refresh: 1379.6 MB
```
