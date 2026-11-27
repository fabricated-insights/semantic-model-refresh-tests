# Harness run 20261122T165257Z-v99b-6a54

- Task: refresh
- Variant: v99b-one-sales-copy
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: 7e08258a-4061-4d68-b3a5-824f179aa2cb
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 26,080 MB, Power Query 25,954 MB, duration 32 min, CPU 6,984 s, rows 28,053,515, model 519 MB (Backup step in XMLA trace)
- Refresh request a5ab9271-80ec-42fa-a8be-f268797983a2, 2026-11-22T16:53:53.627 to 2026-11-22T17:26:06.07, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99b-one-sales-copy on PPU data-1m-v1: refreshed, peak 25,840 MB (2026-11-22T12:24:11Z).
  - Peak change: +240 MB (+0.9%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 26,080 MB vs 604 MB (+25,476 MB), Power Query 25,954 MB vs 529 MB, model 519 MB vs 73 MB.
- Model size in memory when the full refresh started: 643 MB. The refresh may use the SKU maximum minus this: 101,757 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,423 MB: OVER (1076%); F16 4,477 MB: OVER (582%); F32 9,597 MB: OVER (272%); F64 24,957 MB: OVER (104%); PPU 101,757 MB: fits (26%); F2-csv 2,423 MB: OVER (1076%); F2-sql 2,423 MB: OVER (1076%); F64-NE 24,957 MB: OVER (104%); F64-NE-csv 24,957 MB: OVER (104%); F64-NE-api 24,957 MB: OVER (104%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            03d0c1da-34b0-4aba-85d6-ed2d23257e66 TabularSequencePoint       1918.9     0.4       0
                           Sales Flat.Sales Flat       TabularRefresh       1886.0    69.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1871.3    25.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1281.2    25.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1280.8    25.0 2349091
                           Sales Flat.Sales Flat           ExecuteSql       1010.8     0.0       0
                           Sales Flat.Sales Flat              Process        875.2    69.5       0
                           Sales Flat.Sales Flat             ReadData        872.7    69.4 2349091
                   Customer Stats.Customer Stats       TabularRefresh        622.8     2.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        590.0     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        332.7     0.0       0
                   Customer Stats.Customer Stats              Process        290.0     2.5       0
```

## Log

```
2026-11-22T16:53:21Z run 20261122T165257Z-v99b-6a54: variant=v99b-one-sales-copy data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T16:53:30Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T16:53:31Z PPU: v99b-one-sales-copy is 03d0c1da-34b0-4aba-85d6-ed2d23257e66, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T16:53:50Z PPU: model size in memory before the refresh: 642.6 MB
2026-11-22T16:53:53Z PPU: trace started (full)
2026-11-22T16:53:53Z PPU: refresh started, request a5ab9271-80ec-42fa-a8be-f268797983a2
2026-11-22T17:26:08Z PPU: refresh refreshed (Completed) 
2026-11-22T17:26:39Z PPU: trace captured 635 events: ProgressReportEnd 614, ExecutionMetrics 11, CommandEnd 10
2026-11-22T17:26:41Z PPU: model size in memory right after the refresh: 642.6 MB
```
