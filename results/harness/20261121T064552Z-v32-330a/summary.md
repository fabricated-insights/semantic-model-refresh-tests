# Harness run 20261121T064552Z-v32-330a

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: fe93090c-584e-4ad2-8115-7eedd2b3d2aa
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 4,502 MB, Power Query 1,946 MB, duration 11 min, CPU 1,348 s, rows 252,452,475, model 3,071 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request bed09f0c-9b19-4875-8a62-50bc002fff66, 2026-11-21T06:46:50.827 to 2026-11-21T06:58:49.35, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on F64 data-10m-v1: refreshed, peak 4,502 MB (2026-11-21T00:07:48Z).
  - Peak change: +0 MB (+0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 4,502 MB vs 1,842 MB (+2,660 MB), Power Query 1,946 MB vs 1,706 MB, model 3,071 MB vs 700 MB.
- Model size in memory when the full refresh started: 3,071 MB. The refresh may use the SKU maximum minus this: 22,529 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 -5 MB: OVER (-97870%); F16 2,049 MB: OVER (220%); F32 7,169 MB: fits (63%); F64 22,529 MB: fits (20%); PPU 99,329 MB: fits (5%); F2-csv -5 MB: OVER (-97870%); F2-sql -5 MB: OVER (-97870%); F64-NE 22,529 MB: fits (20%); F64-NE-csv 22,529 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint        677.1     0.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        593.5   210.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        588.4   210.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        585.6   209.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        112.2   132.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        109.7   109.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         47.3    27.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.1    27.2        0
                          Sales.Line Share Of Customer       TabularRefresh         44.0    23.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.6    26.8  1679846
                                     Sales.Order Total       TabularRefresh         31.9    19.0        0
                             Sales.Line Share Of Order       TabularRefresh         31.5    16.1        0
```

## Log

```
2026-11-21T06:46:17Z run 20261121T064552Z-v32-330a: variant=v32-calc-columns-aggregate data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T06:46:29Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T06:46:31Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T06:46:50Z F64: model size in memory before the refresh: 3070.6 MB
2026-11-21T06:46:51Z F64: refresh started, request bed09f0c-9b19-4875-8a62-50bc002fff66
2026-11-21T06:59:03Z F64: refresh refreshed (Completed) 
2026-11-21T06:59:03Z F64: monitoring database Monitoring KQL database
2026-11-21T06:59:52Z F64: ExecutionMetrics event found
2026-11-21T07:02:03Z F64: model size in memory right after the refresh: 3070.6 MB
```
