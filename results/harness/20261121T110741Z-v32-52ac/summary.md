# Harness run 20261121T110741Z-v32-52ac

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: c52f6ee3-f0d5-422f-b316-99a8cdac0fa0
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 4,503 MB, Power Query 1,841 MB, duration 14 min, CPU 1,638 s, rows 252,452,475, model 2,311 MB (Backup step in XMLA trace)
- Refresh request ed045fa1-9c4b-465b-bb0a-611e1e8325bf, 2026-11-21T11:09:28.873 to 2026-11-21T11:24:37.693, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on PPU data-10m-v1: refreshed, peak 4,502 MB (2026-11-21T01:50:24Z).
  - Peak change: +1 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 4,503 MB vs 1,963 MB (+2,540 MB), Power Query 1,841 MB vs 1,837 MB, model 2,311 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,996 MB. The refresh may use the SKU maximum minus this: 99,404 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 70 MB: OVER (6451%); F16 2,124 MB: OVER (212%); F32 7,244 MB: fits (62%); F64 22,604 MB: fits (20%); PPU 99,404 MB: fits (5%); F2-csv 70 MB: OVER (6451%); F2-sql 70 MB: OVER (6451%); F64-NE 22,604 MB: fits (20%); F64-NE-csv 22,604 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  6873b8a8-fea6-4828-b1a1-ee4b78ed0d69 TabularSequencePoint        854.8     0.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        741.1   249.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        733.3   249.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        730.8   249.7 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        108.9   127.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        105.4   105.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         64.6    37.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         61.6    37.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         56.2    37.2  1679846
                          Sales.Line Share Of Customer       TabularRefresh         55.7    30.2        0
                                                  <NA>               Commit         50.4     0.0     <NA>
                             Sales.Line Share Of Order       TabularRefresh         38.9    20.4        0
```

## Log

```
2026-11-21T11:08:18Z run 20261121T110741Z-v32-52ac: variant=v32-calc-columns-aggregate data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T11:08:30Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T11:09:07Z PPU: v32-calc-columns-aggregate is 6873b8a8-fea6-4828-b1a1-ee4b78ed0d69, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T11:09:25Z PPU: model size in memory before the refresh: 2996.2 MB
2026-11-21T11:09:28Z PPU: trace started (full)
2026-11-21T11:09:29Z PPU: refresh started, request ed045fa1-9c4b-465b-bb0a-611e1e8325bf
2026-11-21T11:24:41Z PPU: refresh refreshed (Completed) 
2026-11-21T11:25:12Z PPU: trace captured 864 events: ProgressReportEnd 844, ExecutionMetrics 10, CommandEnd 10
2026-11-21T11:25:13Z PPU: model size in memory right after the refresh: 3070.6 MB
```
