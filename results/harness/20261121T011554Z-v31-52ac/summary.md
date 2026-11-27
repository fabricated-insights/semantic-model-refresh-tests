# Harness run 20261121T011554Z-v31-52ac

- Task: refresh
- Variant: v31-calc-columns-row
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 356ade15-d93f-420d-8397-87e3544c64f7
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,624 MB, Power Query 1,756 MB, duration 14 min, CPU 1,678 s, rows 784,544,760, model 2,135 MB (Backup step in XMLA trace)
- Refresh request ff28b139-428b-4c0b-afc5-6def47bcdfee, 2026-11-21T01:18:43.613 to 2026-11-21T01:33:11.66, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v31-calc-columns-row on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 3,624 MB vs 1,841 MB (+1,783 MB), Power Query 1,756 MB vs 1,709 MB, model 2,135 MB vs 778 MB.
- Model size in memory when the full refresh started: 234 MB. The refresh may use the SKU maximum minus this: 102,166 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,832 MB: OVER (128%); F16 4,886 MB: fits (74%); F32 10,006 MB: fits (36%); F64 25,366 MB: fits (14%); PPU 102,166 MB: fits (4%); F2-csv 2,832 MB: OVER (128%); F2-sql 2,832 MB: OVER (128%); F64-NE 25,366 MB: fits (14%); F64-NE-csv 25,366 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  ac3ebe29-9abb-4067-9007-e7d601187a3c TabularSequencePoint        815.2     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        600.2   259.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        593.8   259.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        590.4   259.2 23719935
                                  Sales.Order Line Key       TabularRefresh        157.6    47.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        119.9   163.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        115.9   115.9        0
                                                  <NA>               Commit         49.7     0.0     <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.7    27.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.9    27.4        0
                                   Sales.Customer Name       TabularRefresh         41.1    35.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.9    26.9  1679846
```

## Log

```
2026-11-21T01:18:00Z run 20261121T011554Z-v31-52ac: variant=v31-calc-columns-row data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T01:18:10Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T01:18:16Z PPU: v31-calc-columns-row is ac3ebe29-9abb-4067-9007-e7d601187a3c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:18:40Z PPU: model size in memory before the refresh: 233.5 MB
2026-11-21T01:18:43Z PPU: trace started (full)
2026-11-21T01:18:43Z PPU: refresh started, request ff28b139-428b-4c0b-afc5-6def47bcdfee
2026-11-21T01:33:25Z PPU: refresh refreshed (Completed) 
2026-11-21T01:33:57Z PPU: trace captured 1390 events: ProgressReportEnd 1356, ExecutionMetrics 23, CommandEnd 11
2026-11-21T01:33:58Z PPU: model size in memory right after the refresh: 2939.5 MB
```
