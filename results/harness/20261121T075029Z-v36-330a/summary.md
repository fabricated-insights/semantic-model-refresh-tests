# Harness run 20261121T075029Z-v36-330a

- Task: refresh
- Variant: v36-calc-summary-month-grain
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: d9eb00a3-265d-4ffd-9b3d-03f3d1024738
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 14,684 MB, Power Query 1,705 MB, duration 13 min, CPU 1,471 s, rows 78,870,826, model 1,404 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 33c0a860-6635-4419-b8a7-79e2bb36e38c, 2026-11-21T07:51:54.67 to 2026-11-21T08:05:29.49, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v36-calc-summary-month-grain on F64 data-10m-v1: refreshed, peak 14,685 MB (2026-11-21T01:05:52Z).
  - Peak change: -1 MB (-0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 14,684 MB vs 1,842 MB (+12,842 MB), Power Query 1,705 MB vs 1,706 MB, model 1,404 MB vs 700 MB.
- Model size in memory when the full refresh started: 1,322 MB. The refresh may use the SKU maximum minus this: 24,278 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,744 MB: OVER (842%); F16 3,798 MB: OVER (387%); F32 8,918 MB: OVER (165%); F64 24,278 MB: fits (60%); PPU 101,078 MB: fits (15%); F2-csv 1,744 MB: OVER (842%); F2-sql 1,744 MB: OVER (842%); F64-NE 24,278 MB: fits (60%); F64-NE-csv 24,278 MB: fits (60%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  9ab77bda-e29b-4924-9f6e-10b460e7f7c4 TabularSequencePoint        771.0     2.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        578.9   192.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        570.8   192.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        568.1   192.7 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        174.3   125.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        126.0   139.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        124.2   124.0        0
                           Sales Summary.Sales Summary       TabularRefresh        122.0    78.5        0
                                 Sales Copy.Sales Copy              Process        117.1   102.2        0
                                 Sales Copy.Sales Copy             ReadData        102.4   102.2 23719935
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.9    27.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.7    27.4        0
```

## Log

```
2026-11-21T07:51:04Z run 20261121T075029Z-v36-330a: variant=v36-calc-summary-month-grain data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T07:51:18Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T07:51:38Z F64: v36-calc-summary-month-grain is 9ab77bda-e29b-4924-9f6e-10b460e7f7c4, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T07:51:54Z F64: model size in memory before the refresh: 1322.4 MB
2026-11-21T07:51:54Z F64: refresh started, request 33c0a860-6635-4419-b8a7-79e2bb36e38c
2026-11-21T08:05:37Z F64: refresh refreshed (Completed) 
2026-11-21T08:05:37Z F64: monitoring database Monitoring KQL database
2026-11-21T08:05:39Z F64: ExecutionMetrics event found
2026-11-21T08:07:50Z F64: model size in memory right after the refresh: 1404.5 MB
```
