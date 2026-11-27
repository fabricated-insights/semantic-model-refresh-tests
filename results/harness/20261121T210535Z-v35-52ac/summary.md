# Harness run 20261121T210535Z-v35-52ac

- Task: refresh
- Variant: v35-calc-tables-four-copies
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 3ad60994-b145-4240-b95b-831a6de74074
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 13,321 MB, Power Query 1,592 MB, duration 18 min, CPU 1,855 s, rows 147,082,700, model 3,279 MB (Backup step in XMLA trace)
- Refresh request e5f375e6-04d3-4a25-b387-45e4fbf70798, 2026-11-21T21:07:16.23 to 2026-11-21T21:26:12.44, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v35-calc-tables-four-copies on PPU data-10m-v1: refreshed, peak 13,319 MB (2026-11-21T12:13:46Z).
  - Peak change: +2 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 13,321 MB vs 1,650 MB (+11,671 MB), Power Query 1,592 MB vs 1,195 MB, model 3,279 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,749 MB. The refresh may use the SKU maximum minus this: 99,651 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 317 MB: OVER (4201%); F16 2,371 MB: OVER (562%); F32 7,491 MB: OVER (178%); F64 22,851 MB: fits (58%); PPU 99,651 MB: fits (13%); F2-csv 317 MB: OVER (4201%); F2-sql 317 MB: OVER (4201%); F64-NE 22,851 MB: fits (58%); F64-NE-csv 22,851 MB: fits (58%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec     Rows
            90c2816c-fbb9-4514-ac64-d4da369fe384 TabularSequencePoint       1061.7     2.1        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        573.9   196.9        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        565.4   196.9        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        562.6   196.9 23719935
                           Sales Copy.Sales Copy       TabularRefresh        464.3   426.2        0
                           Sales Copy.Sales Copy              Process        408.9   402.2        0
                           Sales Copy.Sales Copy             ReadData        404.0   402.1 94879740
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        135.6   149.2        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        133.7   133.6        0
                     Sales Summary.Sales Summary       TabularRefresh         96.8    61.5        0
                                            <NA>               Commit         72.2     0.0     <NA>
                           Sales Copy.Sales Copy    AnalyzeEncodeData         64.9   129.6        0
```

## Log

```
2026-11-21T21:06:10Z run 20261121T210535Z-v35-52ac: variant=v35-calc-tables-four-copies data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T21:06:20Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T21:06:54Z PPU: v35-calc-tables-four-copies is 90c2816c-fbb9-4514-ac64-d4da369fe384, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T21:07:12Z PPU: model size in memory before the refresh: 2748.9 MB
2026-11-21T21:07:16Z PPU: trace started (full)
2026-11-21T21:07:16Z PPU: refresh started, request e5f375e6-04d3-4a25-b387-45e4fbf70798
2026-11-21T21:26:29Z PPU: refresh refreshed (Completed) 
2026-11-21T21:27:01Z PPU: trace captured 2916 events: ProgressReportEnd 2896, ExecutionMetrics 10, CommandEnd 10
2026-11-21T21:27:02Z PPU: model size in memory right after the refresh: 2827.8 MB
```
