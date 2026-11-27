# Harness run 20261121T150805Z-v18-52ac

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: d191d669-289c-4cc1-bff0-fab062f9bcbc
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,200 MB, Power Query 3,000 MB, duration 10 min, CPU 1,101 s, rows 25,507,430, model 778 MB (Backup step in XMLA trace)
- Refresh request d4a5e828-ce1a-4672-9af4-debb37c880e6, 2026-11-21T15:11:29.46 to 2026-11-21T15:21:41.767, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on PPU data-10m-v1: refreshed, peak 3,677 MB (2026-11-21T05:52:56Z).
  - Peak change: -477 MB (-13.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 3,200 MB vs 1,650 MB (+1,550 MB), Power Query 3,000 MB vs 1,195 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: OVER (131%); F16 4,494 MB: fits (71%); F32 9,614 MB: fits (33%); F64 24,974 MB: fits (13%); PPU 101,774 MB: fits (3%); F2-csv 2,440 MB: OVER (131%); F2-sql 2,440 MB: OVER (131%); F64-NE 24,974 MB: fits (13%); F64-NE-csv 24,974 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  5f501e01-52ef-4e24-81c1-aa3cafd4c095 TabularSequencePoint        595.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        587.0   178.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        582.7   178.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        580.0   178.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        142.1   154.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        140.4   140.2        0
                 Store Year Summary.Store Year Summary       TabularRefresh         88.3     0.1        0
                 Store Year Summary.Store Year Summary           ExecuteSql         88.2     0.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.1    24.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.8    24.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.7    23.7  1679846
                                                  <NA>               Commit         15.4     0.0     <NA>
```

## Log

```
2026-11-21T15:10:40Z run 20261121T150805Z-v18-52ac: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T15:10:49Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T15:10:59Z PPU: v18-pq-10m-summary is 5f501e01-52ef-4e24-81c1-aa3cafd4c095, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T15:11:25Z PPU: model size in memory before the refresh: 625.7 MB
2026-11-21T15:11:29Z PPU: trace started (full)
2026-11-21T15:11:29Z PPU: refresh started, request d4a5e828-ce1a-4672-9af4-debb37c880e6
2026-11-21T15:22:11Z PPU: refresh refreshed (Completed) 
2026-11-21T15:22:42Z PPU: trace captured 593 events: ProgressReportEnd 573, ExecutionMetrics 10, CommandEnd 10
2026-11-21T15:22:43Z PPU: model size in memory right after the refresh: 700.0 MB
```
