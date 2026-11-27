# Harness run 20261121T202142Z-v32-52ac

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 2657dac6-f519-4bb5-bf6b-a1513212990d
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 4,503 MB, Power Query 1,285 MB, duration 12 min, CPU 1,470 s, rows 252,452,475, model 2,311 MB (Backup step in XMLA trace)
- Refresh request 2cbe1dc3-12cc-4464-9225-fd8872f40a63, 2026-11-21T20:25:08.393 to 2026-11-21T20:37:59.637, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on PPU data-10m-v1: refreshed, peak 4,503 MB (2026-11-21T11:25:12Z).
  - Peak change: +0 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 4,503 MB vs 1,650 MB (+2,853 MB), Power Query 1,285 MB vs 1,195 MB, model 2,311 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,996 MB. The refresh may use the SKU maximum minus this: 99,404 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 70 MB: OVER (6451%); F16 2,124 MB: OVER (212%); F32 7,244 MB: fits (62%); F64 22,604 MB: fits (20%); PPU 99,404 MB: fits (5%); F2-csv 70 MB: OVER (6451%); F2-sql 70 MB: OVER (6451%); F64-NE 22,604 MB: fits (20%); F64-NE-csv 22,604 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  6873b8a8-fea6-4828-b1a1-ee4b78ed0d69 TabularSequencePoint        724.2     0.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        626.6   228.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        618.7   228.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        616.3   228.3 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        113.6   134.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        111.2   111.0        0
                          Sales.Line Share Of Customer       TabularRefresh         51.1    27.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         47.8    28.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.0    28.6        0
                                                  <NA>               Commit         44.1     0.0     <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.8    28.3  1679846
                                     Sales.Order Total       TabularRefresh         37.3    22.3        0
```

## Log

```
2026-11-21T20:23:58Z run 20261121T202142Z-v32-52ac: variant=v32-calc-columns-aggregate data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T20:24:08Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T20:24:40Z PPU: v32-calc-columns-aggregate is 6873b8a8-fea6-4828-b1a1-ee4b78ed0d69, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T20:25:04Z PPU: model size in memory before the refresh: 2996.2 MB
2026-11-21T20:25:08Z PPU: trace started (full)
2026-11-21T20:25:08Z PPU: refresh started, request 2cbe1dc3-12cc-4464-9225-fd8872f40a63
2026-11-21T20:38:20Z PPU: refresh refreshed (Completed) 
2026-11-21T20:38:51Z PPU: trace captured 864 events: ProgressReportEnd 844, ExecutionMetrics 10, CommandEnd 10
2026-11-21T20:38:53Z PPU: model size in memory right after the refresh: 3070.6 MB
```
