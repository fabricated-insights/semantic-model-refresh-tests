# Harness run 20261121T212750Z-v36-52ac

- Task: refresh
- Variant: v36-calc-summary-month-grain
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a68afda4-f2da-4b10-bfa4-400340cc3015
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 14,932 MB, Power Query 1,590 MB, duration 13 min, CPU 1,485 s, rows 78,870,826, model 1,828 MB (Backup step in XMLA trace)
- Refresh request 6d99e65d-9843-40ef-a612-4e18bc74915f, 2026-11-21T21:31:04.04 to 2026-11-21T21:44:45.377, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v36-calc-summary-month-grain on PPU data-10m-v1: refreshed, peak 14,937 MB (2026-11-21T12:29:41Z).
  - Peak change: -5 MB (-0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 14,932 MB vs 1,650 MB (+13,282 MB), Power Query 1,590 MB vs 1,195 MB, model 1,828 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,320 MB. The refresh may use the SKU maximum minus this: 101,080 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,746 MB: OVER (855%); F16 3,800 MB: OVER (393%); F32 8,920 MB: OVER (167%); F64 24,280 MB: fits (61%); PPU 101,080 MB: fits (15%); F2-csv 1,746 MB: OVER (855%); F2-sql 1,746 MB: OVER (855%); F64-NE 24,280 MB: fits (61%); F64-NE-csv 24,280 MB: fits (61%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  12b658b6-453c-4047-85fa-3e02aebcdc2e TabularSequencePoint        779.4     1.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        588.6   198.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        581.2   198.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        579.0   198.2 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        174.0   125.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        135.6   147.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        133.7   133.5        0
                                 Sales Copy.Sales Copy              Process        121.1   103.1        0
                           Sales Summary.Sales Summary       TabularRefresh        120.6    76.5        0
                                 Sales Copy.Sales Copy             ReadData        103.2   103.0 23719935
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.3    26.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.7    26.7        0
```

## Log

```
2026-11-21T21:30:04Z run 20261121T212750Z-v36-52ac: variant=v36-calc-summary-month-grain data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T21:30:16Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T21:30:36Z PPU: v36-calc-summary-month-grain is 12b658b6-453c-4047-85fa-3e02aebcdc2e, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T21:31:00Z PPU: model size in memory before the refresh: 1319.6 MB
2026-11-21T21:31:03Z PPU: trace started (full)
2026-11-21T21:31:04Z PPU: refresh started, request 6d99e65d-9843-40ef-a612-4e18bc74915f
2026-11-21T21:44:46Z PPU: refresh refreshed (Completed) 
2026-11-21T21:45:17Z PPU: trace captured 1379 events: ProgressReportEnd 1359, ExecutionMetrics 10, CommandEnd 10
2026-11-21T21:45:18Z PPU: model size in memory right after the refresh: 1408.5 MB
```
