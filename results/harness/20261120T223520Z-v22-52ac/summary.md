# Harness run 20261120T223520Z-v22-52ac

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a360fe5c-10ed-4f82-a55e-d24511063cf8
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,247 MB, Power Query 1,596 MB, duration 12 min, CPU 1,361 s, rows 215,266,320, model 1,101 MB (Backup step in XMLA trace)
- Refresh request d57db188-964a-4da6-aee6-83ffda8b422b, 2026-11-20T22:38:23.193 to 2026-11-20T22:50:54.377, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v22-dax-calc-columns on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 2,247 MB vs 1,841 MB (+406 MB), Power Query 1,596 MB vs 1,709 MB, model 1,101 MB vs 778 MB.
- Model size in memory when the full refresh started: 98 MB. The refresh may use the SKU maximum minus this: 102,302 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,968 MB: fits (76%); F16 5,022 MB: fits (45%); F32 10,142 MB: fits (22%); F64 25,502 MB: fits (9%); PPU 102,302 MB: fits (2%); F2-csv 2,968 MB: fits (76%); F2-sql 2,968 MB: fits (76%); F64-NE 25,502 MB: fits (9%); F64-NE-csv 25,502 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  f04681eb-fd6e-44c2-902a-dad6c2273007 TabularSequencePoint        726.8     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        647.6   238.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        639.2   238.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        636.5   238.7 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        121.8   142.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        119.2   118.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         67.1    39.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         64.2    39.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         59.7    39.1  1679846
                                Sales.Sales Line Label       TabularRefresh         56.7    56.4        0
                                   Sales.Customer Name       TabularRefresh         43.9    38.2        0
                                                  <NA>               Commit         21.6     0.0     <NA>
```

## Log

```
2026-11-20T22:37:39Z run 20261120T223520Z-v22-52ac: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-20T22:37:50Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T22:37:53Z PPU: v22-dax-calc-columns is f04681eb-fd6e-44c2-902a-dad6c2273007, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:38:19Z PPU: model size in memory before the refresh: 97.8 MB
2026-11-20T22:38:23Z PPU: trace started (full)
2026-11-20T22:38:23Z PPU: refresh started, request d57db188-964a-4da6-aee6-83ffda8b422b
2026-11-20T22:51:05Z PPU: refresh refreshed (Completed) 
2026-11-20T22:51:36Z PPU: trace captured 790 events: ProgressReportEnd 756, ExecutionMetrics 23, CommandEnd 11
2026-11-20T22:51:38Z PPU: model size in memory right after the refresh: 1030.5 MB
```
