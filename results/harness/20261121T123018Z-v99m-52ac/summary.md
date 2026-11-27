# Harness run 20261121T123018Z-v99m-52ac

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a938e910-897c-4798-b696-9b8eea48cbbc
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,717 MB, Power Query 1,195 MB, duration 12 min, CPU 1,305 s, rows 215,496,424, model 1,102 MB (Backup step in XMLA trace)
- Refresh request dd1655cb-554c-44d2-8d63-e4b834b4c6cb, 2026-11-21T12:33:48.607 to 2026-11-21T12:46:02.6, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99m-baseline-pq on PPU data-10m-v1: refreshed, peak 1,717 MB (2026-11-21T03:17:16Z).
  - Peak change: +0 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 1,717 MB vs 1,963 MB (-246 MB), Power Query 1,195 MB vs 1,837 MB, model 1,102 MB vs 778 MB.
- Model size in memory when the full refresh started: 936 MB. The refresh may use the SKU maximum minus this: 101,464 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,130 MB: fits (81%); F16 4,184 MB: fits (41%); F32 9,304 MB: fits (18%); F64 24,664 MB: fits (7%); PPU 101,464 MB: fits (2%); F2-csv 2,130 MB: fits (81%); F2-sql 2,130 MB: fits (81%); F64-NE 24,664 MB: fits (7%); F64-NE-csv 24,664 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  3394eba6-7666-49c7-99a1-cd99723178be TabularSequencePoint        706.5     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        626.3   238.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        618.3   238.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        616.4   237.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        106.5   125.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        104.0   103.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         57.4    33.8        0
                                Sales.Sales Line Label       TabularRefresh         55.4    54.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         53.3    33.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         49.3    33.2  1679846
                                   Sales.Customer Name       TabularRefresh         39.4    34.0        0
                                                  <NA>               Commit         24.2     0.0     <NA>
```

## Log

```
2026-11-21T12:32:56Z run 20261121T123018Z-v99m-52ac: variant=v99m-baseline-pq data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T12:33:06Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T12:33:19Z PPU: v99m-baseline-pq is 3394eba6-7666-49c7-99a1-cd99723178be, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T12:33:45Z PPU: model size in memory before the refresh: 936.1 MB
2026-11-21T12:33:48Z PPU: trace started (full)
2026-11-21T12:33:48Z PPU: refresh started, request dd1655cb-554c-44d2-8d63-e4b834b4c6cb
2026-11-21T12:46:30Z PPU: refresh refreshed (Completed) 
2026-11-21T12:47:01Z PPU: trace captured 887 events: ProgressReportEnd 867, ExecutionMetrics 10, CommandEnd 10
2026-11-21T12:47:03Z PPU: model size in memory right after the refresh: 1033.2 MB
```
