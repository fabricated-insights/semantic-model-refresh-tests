# Harness run 20261121T200147Z-v31-52ac

- Task: refresh
- Variant: v31-calc-columns-row
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 2041ee97-b29b-49fd-bfb0-31a3402b6022
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,623 MB, Power Query 1,709 MB, duration 16 min, CPU 1,889 s, rows 784,544,760, model 2,135 MB (Backup step in XMLA trace)
- Refresh request e86d8884-ed4c-4672-88c2-072466b3caff, 2026-11-21T20:03:07.277 to 2026-11-21T20:20:08.507, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v31-calc-columns-row on PPU data-10m-v1: refreshed, peak 3,624 MB (2026-11-21T11:07:04Z).
  - Peak change: -1 MB (-0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 3,623 MB vs 1,650 MB (+1,973 MB), Power Query 1,709 MB vs 1,195 MB, model 2,135 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,940 MB. The refresh may use the SKU maximum minus this: 99,460 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 126 MB: OVER (2864%); F16 2,180 MB: OVER (166%); F32 7,300 MB: fits (50%); F64 22,660 MB: fits (16%); PPU 99,460 MB: fits (4%); F2-csv 126 MB: OVER (2864%); F2-sql 126 MB: OVER (2864%); F64-NE 22,660 MB: fits (16%); F64-NE-csv 22,660 MB: fits (16%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  ac3ebe29-9abb-4067-9007-e7d601187a3c TabularSequencePoint        965.9     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        744.5   292.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        734.6   292.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        731.1   292.6 23719935
                                  Sales.Order Line Key       TabularRefresh        161.7    48.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        123.4   161.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        118.3   117.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         66.0    34.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         60.7    34.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         55.5    34.0  1679846
                                                  <NA>               Commit         51.7     0.0     <NA>
                                   Sales.Customer Name       TabularRefresh         42.0    36.2        0
```

## Log

```
2026-11-21T20:02:33Z run 20261121T200147Z-v31-52ac: variant=v31-calc-columns-row data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T20:02:43Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T20:02:45Z PPU: v31-calc-columns-row is ac3ebe29-9abb-4067-9007-e7d601187a3c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T20:03:03Z PPU: model size in memory before the refresh: 2939.5 MB
2026-11-21T20:03:07Z PPU: trace started (full)
2026-11-21T20:03:07Z PPU: refresh started, request e86d8884-ed4c-4672-88c2-072466b3caff
2026-11-21T20:20:20Z PPU: refresh refreshed (Completed) 
2026-11-21T20:20:51Z PPU: trace captured 1375 events: ProgressReportEnd 1355, ExecutionMetrics 10, CommandEnd 10
2026-11-21T20:20:52Z PPU: model size in memory right after the refresh: 2939.5 MB
```
