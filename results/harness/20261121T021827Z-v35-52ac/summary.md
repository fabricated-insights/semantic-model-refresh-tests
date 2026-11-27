# Harness run 20261121T021827Z-v35-52ac

- Task: refresh
- Variant: v35-calc-tables-four-copies
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: f892eb33-7f7e-4ceb-a91e-e6f56517c930
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 13,324 MB, Power Query 1,835 MB, duration 19 min, CPU 1,904 s, rows 147,082,700, model 3,278 MB (Backup step in XMLA trace)
- Refresh request 15f45ff0-e5bd-4695-9cf5-e371006313d0, 2026-11-21T02:21:57.193 to 2026-11-21T02:41:54.567, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v35-calc-tables-four-copies on PPU data-10m-v1: refreshed, peak 13,141 MB (2026-11-20T15:49:58Z).
  - Peak change: +183 MB (+1.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 13,324 MB vs 1,841 MB (+11,483 MB), Power Query 1,835 MB vs 1,709 MB, model 3,278 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,732 MB. The refresh may use the SKU maximum minus this: 99,668 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 334 MB: OVER (3992%); F16 2,388 MB: OVER (558%); F32 7,508 MB: OVER (177%); F64 22,868 MB: fits (58%); PPU 99,668 MB: fits (13%); F2-csv 334 MB: OVER (3992%); F2-sql 334 MB: OVER (3992%); F64-NE 22,868 MB: fits (58%); F64-NE-csv 22,868 MB: fits (58%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec     Rows
            90c2816c-fbb9-4514-ac64-d4da369fe384 TabularSequencePoint       1114.4     2.1        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        604.0   188.8        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        595.2   188.7        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        592.8   188.7 23719935
                           Sales Copy.Sales Copy       TabularRefresh        486.7   445.7        0
                           Sales Copy.Sales Copy              Process        432.6   423.4        0
                           Sales Copy.Sales Copy             ReadData        424.8   423.3 94879740
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        137.6   151.4        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        135.8   135.6        0
                     Sales Summary.Sales Summary       TabularRefresh        100.1    64.8        0
                                            <NA>               Commit         78.4     0.0     <NA>
                           Sales Copy.Sales Copy    AnalyzeEncodeData         67.5   130.5        0
```

## Log

```
2026-11-21T02:20:42Z run 20261121T021827Z-v35-52ac: variant=v35-calc-tables-four-copies data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T02:20:53Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T02:21:28Z PPU: v35-calc-tables-four-copies is 90c2816c-fbb9-4514-ac64-d4da369fe384, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T02:21:53Z PPU: model size in memory before the refresh: 2732.2 MB
2026-11-21T02:21:57Z PPU: trace started (full)
2026-11-21T02:21:57Z PPU: refresh started, request 15f45ff0-e5bd-4695-9cf5-e371006313d0
2026-11-21T02:42:10Z PPU: refresh refreshed (Completed) 
2026-11-21T02:42:42Z PPU: trace captured 2942 events: ProgressReportEnd 2897, ExecutionMetrics 34, CommandEnd 11
2026-11-21T02:42:43Z PPU: model size in memory right after the refresh: 2826.5 MB
```
