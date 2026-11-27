# Harness run 20261120T201831Z-v18-52ac

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: bb1cd865-a1b9-4b31-9023-e8e9a4d57575
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,598 MB, Power Query 2,517 MB, duration 10 min, CPU 1,100 s, rows 25,507,430, model 778 MB (Backup step in XMLA trace)
- Refresh request 1f53500f-9dea-489e-bbf5-8bbc1a1db5db, 2026-11-20T20:19:40.227 to 2026-11-20T20:29:44.23, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v18-pq-10m-summary on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 2,598 MB vs 1,841 MB (+757 MB), Power Query 2,517 MB vs 1,709 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 102,334 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (87%); F16 5,054 MB: fits (51%); F32 10,174 MB: fits (26%); F64 25,534 MB: fits (10%); PPU 102,334 MB: fits (3%); F2-csv 3,000 MB: fits (87%); F2-sql 3,000 MB: fits (87%); F64-NE 25,534 MB: fits (10%); F64-NE-csv 25,534 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  5f501e01-52ef-4e24-81c1-aa3cafd4c095 TabularSequencePoint        584.3     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        576.6   192.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        569.1   192.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        566.6   192.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        128.0   140.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        126.2   126.0        0
                 Store Year Summary.Store Year Summary       TabularRefresh         86.8     0.0        0
                 Store Year Summary.Store Year Summary           ExecuteSql         86.7     0.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.2    25.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.5    25.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         41.8    24.8  1679846
                                                  <NA>               Commit         16.3     0.0     <NA>
```

## Log

```
2026-11-20T20:19:08Z run 20261120T201831Z-v18-52ac: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-20T20:19:18Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T20:19:19Z PPU: v18-pq-10m-summary is 5f501e01-52ef-4e24-81c1-aa3cafd4c095, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T20:19:36Z PPU: model size in memory before the refresh: 66.2 MB
2026-11-20T20:19:40Z PPU: trace started (full)
2026-11-20T20:19:40Z PPU: refresh started, request 1f53500f-9dea-489e-bbf5-8bbc1a1db5db
2026-11-20T20:29:52Z PPU: refresh refreshed (Completed) 
2026-11-20T20:30:22Z PPU: trace captured 608 events: ProgressReportEnd 574, ExecutionMetrics 23, CommandEnd 11
2026-11-20T20:30:24Z PPU: model size in memory right after the refresh: 700.0 MB
```
