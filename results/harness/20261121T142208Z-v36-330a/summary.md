# Harness run 20261121T142208Z-v36-330a

- Task: refresh
- Variant: v36-calc-summary-month-grain
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 1e23a98c-ef61-4df1-a734-5d33313f69dc
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 14,759 MB, Power Query 1,718 MB, duration 13 min, CPU 1,489 s, rows 78,870,826, model 1,403 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 28df1611-cc82-4510-898a-95f0d7d446ff, 2026-11-21T14:23:17.413 to 2026-11-21T14:37:00.83, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v36-calc-summary-month-grain on F64 data-10m-v1: refreshed, peak 14,684 MB (2026-11-21T08:07:48Z).
  - Peak change: +75 MB (+0.5%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 14,759 MB vs 1,649 MB (+13,110 MB), Power Query 1,718 MB vs 1,417 MB, model 1,403 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,404 MB. The refresh may use the SKU maximum minus this: 24,196 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,662 MB: OVER (888%); F16 3,716 MB: OVER (397%); F32 8,836 MB: OVER (167%); F64 24,196 MB: fits (61%); PPU 100,996 MB: fits (15%); F2-csv 1,662 MB: OVER (888%); F2-sql 1,662 MB: OVER (888%); F64-NE 24,196 MB: fits (61%); F64-NE-csv 24,196 MB: fits (61%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  9ab77bda-e29b-4924-9f6e-10b460e7f7c4 TabularSequencePoint        779.6     2.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        591.2   202.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        582.9   202.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        580.8   202.2 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        171.5   125.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        123.1   135.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        121.3   120.1        0
                           Sales Summary.Sales Summary       TabularRefresh        117.4    74.6        0
                                 Sales Copy.Sales Copy              Process        116.8   102.2        0
                                 Sales Copy.Sales Copy             ReadData        102.3   102.2 23719935
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         55.9    29.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.9    29.0        0
```

## Log

```
2026-11-21T14:22:44Z run 20261121T142208Z-v36-330a: variant=v36-calc-summary-month-grain data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T14:22:57Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T14:22:59Z F64: v36-calc-summary-month-grain is 9ab77bda-e29b-4924-9f6e-10b460e7f7c4, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T14:23:17Z F64: model size in memory before the refresh: 1404.5 MB
2026-11-21T14:23:17Z F64: refresh started, request 28df1611-cc82-4510-898a-95f0d7d446ff
2026-11-21T14:37:30Z F64: refresh refreshed (Completed) 
2026-11-21T14:37:30Z F64: monitoring database Monitoring KQL database
2026-11-21T14:37:48Z F64: ExecutionMetrics event found
2026-11-21T14:39:58Z F64: model size in memory right after the refresh: 1403.0 MB
```
