# Harness run 20261121T024314Z-v36-52ac

- Task: refresh
- Variant: v36-calc-summary-month-grain
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: aa673c2a-5be9-49c9-b215-45a71940bc0a
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 14,934 MB, Power Query 1,713 MB, duration 13 min, CPU 1,471 s, rows 78,870,826, model 1,823 MB (Backup step in XMLA trace)
- Refresh request dd4dd48b-cd3c-49fb-9bd0-3597ca50a0d2, 2026-11-21T02:46:35.473 to 2026-11-21T02:59:53.247, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v36-calc-summary-month-grain on PPU data-10m-v1: refreshed, peak 14,931 MB (2026-11-20T16:13:58Z).
  - Peak change: +3 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 14,934 MB vs 1,841 MB (+13,093 MB), Power Query 1,713 MB vs 1,709 MB, model 1,823 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,316 MB. The refresh may use the SKU maximum minus this: 101,084 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,750 MB: OVER (853%); F16 3,804 MB: OVER (393%); F32 8,924 MB: OVER (167%); F64 24,284 MB: fits (61%); PPU 101,084 MB: fits (15%); F2-csv 1,750 MB: OVER (853%); F2-sql 1,750 MB: OVER (853%); F64-NE 24,284 MB: fits (61%); F64-NE-csv 24,284 MB: fits (61%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  12b658b6-453c-4047-85fa-3e02aebcdc2e TabularSequencePoint        755.6     1.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        578.4   187.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        572.1   187.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        568.3   187.0 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        161.3   117.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        160.1   172.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        158.4   158.2        0
                           Sales Summary.Sales Summary       TabularRefresh        112.3    71.9        0
                                 Sales Copy.Sales Copy              Process        108.9    96.0        0
                                 Sales Copy.Sales Copy             ReadData         96.2    96.0 23719935
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.2    25.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.4    25.2        0
```

## Log

```
2026-11-21T02:45:29Z run 20261121T024314Z-v36-52ac: variant=v36-calc-summary-month-grain data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T02:45:38Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T02:45:58Z PPU: v36-calc-summary-month-grain is 12b658b6-453c-4047-85fa-3e02aebcdc2e, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T02:46:31Z PPU: model size in memory before the refresh: 1315.9 MB
2026-11-21T02:46:35Z PPU: trace started (full)
2026-11-21T02:46:35Z PPU: refresh started, request dd4dd48b-cd3c-49fb-9bd0-3597ca50a0d2
2026-11-21T03:00:17Z PPU: refresh refreshed (Completed) 
2026-11-21T03:00:48Z PPU: trace captured 1405 events: ProgressReportEnd 1360, ExecutionMetrics 34, CommandEnd 11
2026-11-21T03:00:50Z PPU: model size in memory right after the refresh: 1404.2 MB
```
