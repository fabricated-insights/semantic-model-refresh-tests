# Harness run 20261121T121434Z-v36-52ac

- Task: refresh
- Variant: v36-calc-summary-month-grain
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 68bd97f9-fb6d-4b21-933f-b3e0376fbf03
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 14,937 MB, Power Query 1,966 MB, duration 13 min, CPU 1,457 s, rows 78,870,826, model 1,824 MB (Backup step in XMLA trace)
- Refresh request e643276f-36d6-4fe1-b0bf-85def3780db6, 2026-11-21T12:15:57.803 to 2026-11-21T12:29:08.363, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v36-calc-summary-month-grain on PPU data-10m-v1: refreshed, peak 14,934 MB (2026-11-21T03:00:48Z).
  - Peak change: +3 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 14,937 MB vs 1,963 MB (+12,974 MB), Power Query 1,966 MB vs 1,837 MB, model 1,824 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,319 MB. The refresh may use the SKU maximum minus this: 101,081 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,747 MB: OVER (855%); F16 3,801 MB: OVER (393%); F32 8,921 MB: OVER (167%); F64 24,281 MB: fits (62%); PPU 101,081 MB: fits (15%); F2-csv 1,747 MB: OVER (855%); F2-sql 1,747 MB: OVER (855%); F64-NE 24,281 MB: fits (62%); F64-NE-csv 24,281 MB: fits (62%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  12b658b6-453c-4047-85fa-3e02aebcdc2e TabularSequencePoint        750.6     1.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        570.8   182.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        563.7   182.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        560.1   182.7 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        163.8   118.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        158.4   170.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        156.4   156.2        0
                                 Sales Copy.Sales Copy              Process        113.1    97.9        0
                           Sales Summary.Sales Summary       TabularRefresh        113.0    72.2        0
                                 Sales Copy.Sales Copy             ReadData         98.0    97.9 23719935
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         51.8    26.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.3    26.8        0
```

## Log

```
2026-11-21T12:15:08Z run 20261121T121434Z-v36-52ac: variant=v36-calc-summary-month-grain data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T12:15:17Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T12:15:37Z PPU: v36-calc-summary-month-grain is 12b658b6-453c-4047-85fa-3e02aebcdc2e, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T12:15:54Z PPU: model size in memory before the refresh: 1319.3 MB
2026-11-21T12:15:57Z PPU: trace started (full)
2026-11-21T12:15:57Z PPU: refresh started, request e643276f-36d6-4fe1-b0bf-85def3780db6
2026-11-21T12:29:10Z PPU: refresh refreshed (Completed) 
2026-11-21T12:29:41Z PPU: trace captured 1379 events: ProgressReportEnd 1359, ExecutionMetrics 10, CommandEnd 10
2026-11-21T12:29:42Z PPU: model size in memory right after the refresh: 1404.5 MB
```
