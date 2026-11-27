# Harness run 20261121T115150Z-v35-52ac

- Task: refresh
- Variant: v35-calc-tables-four-copies
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 2cb17268-6f11-4844-9161-b1a9b3c3883c
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 13,319 MB, Power Query 1,198 MB, duration 18 min, CPU 1,888 s, rows 147,082,700, model 3,284 MB (Backup step in XMLA trace)
- Refresh request b82b4fbe-876f-4f5f-ae65-c6e52f2f88e9, 2026-11-21T11:53:31.317 to 2026-11-21T12:13:07.117, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v35-calc-tables-four-copies on PPU data-10m-v1: refreshed, peak 13,324 MB (2026-11-21T02:42:42Z).
  - Peak change: -5 MB (-0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 13,319 MB vs 1,963 MB (+11,356 MB), Power Query 1,198 MB vs 1,837 MB, model 3,284 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,743 MB. The refresh may use the SKU maximum minus this: 99,657 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 323 MB: OVER (4118%); F16 2,377 MB: OVER (560%); F32 7,497 MB: OVER (178%); F64 22,857 MB: fits (58%); PPU 99,657 MB: fits (13%); F2-csv 323 MB: OVER (4118%); F2-sql 323 MB: OVER (4118%); F64-NE 22,857 MB: fits (58%); F64-NE-csv 22,857 MB: fits (58%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec     Rows
            90c2816c-fbb9-4514-ac64-d4da369fe384 TabularSequencePoint       1093.3     2.0        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        555.6   191.7        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        547.6   191.7        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        545.2   191.7 23719935
                           Sales Copy.Sales Copy       TabularRefresh        513.3   472.1        0
                           Sales Copy.Sales Copy              Process        447.9   440.6        0
                           Sales Copy.Sales Copy             ReadData        444.5   440.5 94879740
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        122.6   135.6        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        120.8   120.6        0
                     Sales Summary.Sales Summary       TabularRefresh        112.3    73.0        0
                                            <NA>               Commit         80.8     0.0     <NA>
                           Sales Copy.Sales Copy    AnalyzeEncodeData         74.1   131.3        0
```

## Log

```
2026-11-21T11:52:24Z run 20261121T115150Z-v35-52ac: variant=v35-calc-tables-four-copies data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T11:52:35Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T11:53:10Z PPU: v35-calc-tables-four-copies is 90c2816c-fbb9-4514-ac64-d4da369fe384, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T11:53:27Z PPU: model size in memory before the refresh: 2742.6 MB
2026-11-21T11:53:31Z PPU: trace started (full)
2026-11-21T11:53:31Z PPU: refresh started, request b82b4fbe-876f-4f5f-ae65-c6e52f2f88e9
2026-11-21T12:13:14Z PPU: refresh refreshed (Completed) 
2026-11-21T12:13:46Z PPU: trace captured 2916 events: ProgressReportEnd 2896, ExecutionMetrics 10, CommandEnd 10
2026-11-21T12:13:47Z PPU: model size in memory right after the refresh: 2832.8 MB
```
