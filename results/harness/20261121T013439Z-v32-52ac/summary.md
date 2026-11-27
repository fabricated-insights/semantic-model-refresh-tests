# Harness run 20261121T013439Z-v32-52ac

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b2253115-a537-4a59-a9c3-f837db07a4b9
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 4,502 MB, Power Query 1,770 MB, duration 11 min, CPU 1,381 s, rows 252,452,475, model 2,311 MB (Backup step in XMLA trace)
- Refresh request 14f13be9-fd5e-4181-9465-4a8344a9326a, 2026-11-21T01:37:41.45 to 2026-11-21T01:49:42.87, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v32-calc-columns-aggregate on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 4,502 MB vs 1,841 MB (+2,661 MB), Power Query 1,770 MB vs 1,709 MB, model 2,311 MB vs 778 MB.
- Model size in memory when the full refresh started: 341 MB. The refresh may use the SKU maximum minus this: 102,059 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,725 MB: OVER (165%); F16 4,779 MB: fits (94%); F32 9,899 MB: fits (45%); F64 25,259 MB: fits (18%); PPU 102,059 MB: fits (4%); F2-csv 2,725 MB: OVER (165%); F2-sql 2,725 MB: OVER (165%); F64-NE 25,259 MB: fits (18%); F64-NE-csv 25,259 MB: fits (18%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  6873b8a8-fea6-4828-b1a1-ee4b78ed0d69 TabularSequencePoint        675.7     0.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        583.3   216.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        576.8   216.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        574.5   216.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        103.6   124.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        101.0   100.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         47.6    28.3        0
                          Sales.Line Share Of Customer       TabularRefresh         46.8    25.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.0    28.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.8    28.0  1679846
                                                  <NA>               Commit         40.8     0.0     <NA>
                             Sales.Line Share Of Order       TabularRefresh         34.7    17.5        0
```

## Log

```
2026-11-21T01:36:57Z run 20261121T013439Z-v32-52ac: variant=v32-calc-columns-aggregate data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T01:37:09Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T01:37:15Z PPU: v32-calc-columns-aggregate is 6873b8a8-fea6-4828-b1a1-ee4b78ed0d69, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:37:37Z PPU: model size in memory before the refresh: 341.3 MB
2026-11-21T01:37:41Z PPU: trace started (full)
2026-11-21T01:37:41Z PPU: refresh started, request 14f13be9-fd5e-4181-9465-4a8344a9326a
2026-11-21T01:49:53Z PPU: refresh refreshed (Completed) 
2026-11-21T01:50:24Z PPU: trace captured 890 events: ProgressReportEnd 845, ExecutionMetrics 34, CommandEnd 11
2026-11-21T01:50:26Z PPU: model size in memory right after the refresh: 3070.6 MB
```
