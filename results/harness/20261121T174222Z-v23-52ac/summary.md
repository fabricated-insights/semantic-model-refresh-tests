# Harness run 20261121T174222Z-v23-52ac

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: f5d3ee75-8c22-40e0-aa3e-9f5bd1b542dd
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 13,314 MB, Power Query 1,412 MB, duration 13 min, CPU 1,441 s, rows 75,922,895, model 1,832 MB (Backup step in XMLA trace)
- Refresh request 3fbc0f82-1521-4d85-928c-9b5288ac4268, 2026-11-21T17:45:44.837 to 2026-11-21T17:58:57.8, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on PPU data-10m-v1: refreshed, peak 13,321 MB (2026-11-21T08:31:07Z).
  - Peak change: -7 MB (-0.1%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 13,314 MB vs 1,650 MB (+11,664 MB), Power Query 1,412 MB vs 1,195 MB, model 1,832 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,382 MB. The refresh may use the SKU maximum minus this: 101,018 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,684 MB: OVER (791%); F16 3,738 MB: OVER (356%); F32 8,858 MB: OVER (150%); F64 24,218 MB: fits (55%); PPU 101,018 MB: fits (13%); F2-csv 1,684 MB: OVER (791%); F2-sql 1,684 MB: OVER (791%); F64-NE 24,218 MB: fits (55%); F64-NE-csv 24,218 MB: fits (55%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  316478cf-dbf2-484e-9234-3f1cb86faffd TabularSequencePoint        750.5     2.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        572.1   193.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        564.7   193.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        561.7   193.0 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        161.4   126.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        134.0   146.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        132.3   132.1        0
                                 Sales Copy.Sales Copy              Process        106.2   103.0        0
                                 Sales Copy.Sales Copy             ReadData        103.0   103.0 23719935
                           Sales Summary.Sales Summary       TabularRefresh         95.8    60.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.3    27.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.9    27.5        0
```

## Log

```
2026-11-21T17:45:02Z run 20261121T174222Z-v23-52ac: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T17:45:11Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T17:45:13Z PPU: v23-dax-calc-tables is 316478cf-dbf2-484e-9234-3f1cb86faffd, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T17:45:41Z PPU: model size in memory before the refresh: 1382.3 MB
2026-11-21T17:45:44Z PPU: trace started (full)
2026-11-21T17:45:44Z PPU: refresh started, request 3fbc0f82-1521-4d85-928c-9b5288ac4268
2026-11-21T17:59:27Z PPU: refresh refreshed (Completed) 
2026-11-21T17:59:58Z PPU: trace captured 1352 events: ProgressReportEnd 1332, ExecutionMetrics 10, CommandEnd 10
2026-11-21T17:59:59Z PPU: model size in memory right after the refresh: 1381.2 MB
```
