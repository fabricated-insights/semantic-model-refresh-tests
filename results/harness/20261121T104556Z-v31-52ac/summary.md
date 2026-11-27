# Harness run 20261121T104556Z-v31-52ac

- Task: refresh
- Variant: v31-calc-columns-row
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 42f04f5a-c500-4898-9683-ca50135d22a0
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,624 MB, Power Query 1,283 MB, duration 16 min, CPU 1,839 s, rows 784,544,760, model 2,135 MB (Backup step in XMLA trace)
- Refresh request a13cd8ac-d67d-432a-8f08-029dc3865ae7, 2026-11-21T10:49:50.093 to 2026-11-21T11:06:26.203, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v31-calc-columns-row on PPU data-10m-v1: refreshed, peak 3,624 MB (2026-11-21T01:33:57Z).
  - Peak change: +0 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 3,624 MB vs 1,963 MB (+1,661 MB), Power Query 1,283 MB vs 1,837 MB, model 2,135 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,395 MB. The refresh may use the SKU maximum minus this: 100,005 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 671 MB: OVER (540%); F16 2,725 MB: OVER (133%); F32 7,845 MB: fits (46%); F64 23,205 MB: fits (16%); PPU 100,005 MB: fits (4%); F2-csv 671 MB: OVER (540%); F2-sql 671 MB: OVER (540%); F64-NE 23,205 MB: fits (16%); F64-NE-csv 23,205 MB: fits (16%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  ac3ebe29-9abb-4067-9007-e7d601187a3c TabularSequencePoint        931.6     0.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        662.8   281.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        646.7   281.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        643.2   281.2 23719935
                                  Sales.Order Line Key       TabularRefresh        202.5    54.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        123.6   163.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        119.1   118.6        0
                                                  <NA>               Commit         61.4     0.0     <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         55.6    32.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.3    32.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         47.2    31.6  1679846
                                   Sales.Customer Name       TabularRefresh         42.8    36.9        0
```

## Log

```
2026-11-21T10:48:40Z run 20261121T104556Z-v31-52ac: variant=v31-calc-columns-row data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T10:48:48Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T10:49:19Z PPU: v31-calc-columns-row is ac3ebe29-9abb-4067-9007-e7d601187a3c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T10:49:46Z PPU: model size in memory before the refresh: 2395.0 MB
2026-11-21T10:49:50Z PPU: trace started (full)
2026-11-21T10:49:50Z PPU: refresh started, request a13cd8ac-d67d-432a-8f08-029dc3865ae7
2026-11-21T11:06:33Z PPU: refresh refreshed (Completed) 
2026-11-21T11:07:04Z PPU: trace captured 1387 events: ProgressReportEnd 1355, ExecutionMetrics 22, CommandEnd 10
2026-11-21T11:07:05Z PPU: model size in memory right after the refresh: 2939.5 MB
```
