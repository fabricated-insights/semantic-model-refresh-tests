# Harness run 20261121T103343Z-v30-52ac

- Task: refresh
- Variant: v30-double-instead-of-fixed
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 4d0351ff-a43a-4d26-bee4-1d120d066438
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,511 MB, Power Query 1,929 MB, duration 9 min, CPU 1,030 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request c69b70e1-2e4a-4ca7-8e33-b4a933bd9cbe, 2026-11-21T10:34:51.9 to 2026-11-21T10:44:19.133, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v30-double-instead-of-fixed on PPU data-10m-v1: refreshed, peak 2,351 MB (2026-11-21T01:15:26Z).
  - Peak change: +160 MB (+6.8%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 2,511 MB vs 1,963 MB (+548 MB), Power Query 1,929 MB vs 1,837 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: OVER (103%); F16 4,494 MB: fits (56%); F32 9,614 MB: fits (26%); F64 24,974 MB: fits (10%); PPU 101,774 MB: fits (2%); F2-csv 2,440 MB: OVER (103%); F2-sql 2,440 MB: OVER (103%); F64-NE 24,974 MB: fits (10%); F64-NE-csv 24,974 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  9e47cacd-824d-4e24-8998-6f639088fddf TabularSequencePoint        545.3     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        537.0   207.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        528.9   207.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        525.3   207.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        153.6   167.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        151.6   151.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         53.6    30.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         50.8    30.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         46.4    30.1  1679846
                                                  <NA>               Commit         18.4     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.1    19.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.0     0.0        0
```

## Log

```
2026-11-21T10:34:16Z run 20261121T103343Z-v30-52ac: variant=v30-double-instead-of-fixed data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T10:34:24Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T10:34:34Z PPU: v30-double-instead-of-fixed is 9e47cacd-824d-4e24-8998-6f639088fddf, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T10:34:48Z PPU: model size in memory before the refresh: 626.3 MB
2026-11-21T10:34:51Z PPU: trace started (full)
2026-11-21T10:34:52Z PPU: refresh started, request c69b70e1-2e4a-4ca7-8e33-b4a933bd9cbe
2026-11-21T10:44:33Z PPU: refresh refreshed (Completed) 
2026-11-21T10:45:04Z PPU: trace captured 587 events: ProgressReportEnd 555, ExecutionMetrics 22, CommandEnd 10
2026-11-21T10:45:06Z PPU: model size in memory right after the refresh: 700.7 MB
```
