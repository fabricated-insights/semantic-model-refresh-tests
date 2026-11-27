# Harness run 20261120T225204Z-v23-52ac

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 265e5101-2949-4562-be62-4dd2b140c1a6
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 13,315 MB, Power Query 1,380 MB, duration 13 min, CPU 1,443 s, rows 75,922,895, model 1,834 MB (Backup step in XMLA trace)
- Refresh request 509edf52-8bb4-4968-88d5-0f5f6f4f73d7, 2026-11-20T22:54:56.443 to 2026-11-20T23:08:30.343, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on PPU data-10m-v1: refreshed, peak 13,315 MB (2026-11-18T12:09:36Z).
  - Peak change: +0 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 13,315 MB vs 1,841 MB (+11,474 MB), Power Query 1,380 MB vs 1,709 MB, model 1,834 MB vs 778 MB.
- Model size in memory when the full refresh started: 149 MB. The refresh may use the SKU maximum minus this: 102,251 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,917 MB: OVER (456%); F16 4,971 MB: OVER (268%); F32 10,091 MB: OVER (132%); F64 25,451 MB: fits (52%); PPU 102,251 MB: fits (13%); F2-csv 2,917 MB: OVER (456%); F2-sql 2,917 MB: OVER (456%); F64-NE 25,451 MB: fits (52%); F64-NE-csv 25,451 MB: fits (52%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  316478cf-dbf2-484e-9234-3f1cb86faffd TabularSequencePoint        764.3     2.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        579.2   190.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        570.9   189.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        568.1   189.9 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        167.6   131.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        134.1   146.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        132.3   131.9        0
                                 Sales Copy.Sales Copy              Process        111.1   106.8        0
                                 Sales Copy.Sales Copy             ReadData        107.2   106.8 23719935
                           Sales Summary.Sales Summary       TabularRefresh        100.8    65.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.4    25.1        0
                                                  <NA>               Commit         46.4     0.0     <NA>
```

## Log

```
2026-11-20T22:54:16Z run 20261120T225204Z-v23-52ac: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-20T22:54:26Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T22:54:30Z PPU: v23-dax-calc-tables is 316478cf-dbf2-484e-9234-3f1cb86faffd, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:54:52Z PPU: model size in memory before the refresh: 148.7 MB
2026-11-20T22:54:56Z PPU: trace started (full)
2026-11-20T22:54:56Z PPU: refresh started, request 509edf52-8bb4-4968-88d5-0f5f6f4f73d7
2026-11-20T23:08:39Z PPU: refresh refreshed (Completed) 
2026-11-20T23:09:09Z PPU: trace captured 1367 events: ProgressReportEnd 1333, ExecutionMetrics 23, CommandEnd 11
2026-11-20T23:09:11Z PPU: model size in memory right after the refresh: 1383.4 MB
```
