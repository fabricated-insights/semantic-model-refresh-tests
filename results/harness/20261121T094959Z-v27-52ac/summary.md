# Harness run 20261121T094959Z-v27-52ac

- Task: refresh
- Variant: v27-high-cardinality-visuals
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 28164a67-14a9-4b59-a72b-0c35a85e97ea
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,651 MB, Power Query 1,420 MB, duration 9 min, CPU 986 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request 20046924-4eab-488e-8f8d-015d6ea8b978, 2026-11-21T09:53:07.637 to 2026-11-21T10:02:55.743, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v27-high-cardinality-visuals on PPU data-10m-v1: refreshed, peak 1,657 MB (2026-11-21T00:33:33Z).
  - Peak change: -6 MB (-0.4%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 1,651 MB vs 1,963 MB (-312 MB), Power Query 1,420 MB vs 1,837 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: fits (68%); F16 4,494 MB: fits (37%); F32 9,614 MB: fits (17%); F64 24,974 MB: fits (7%); PPU 101,774 MB: fits (2%); F2-csv 2,440 MB: fits (68%); F2-sql 2,440 MB: fits (68%); F64-NE 24,974 MB: fits (7%); F64-NE-csv 24,974 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  c613573e-80fa-4597-8fae-8cbf73e69fa6 TabularSequencePoint        567.6     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        559.9   178.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        552.8   178.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        549.4   178.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        141.2   154.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        139.4   139.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         42.0    23.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         39.2    23.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         35.5    23.4  1679846
                                                  <NA>               Commit         16.8     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.7    18.8        0
                                    Sales.Order Number       TabularRefresh          7.0     0.0        0
```

## Log

```
2026-11-21T09:52:22Z run 20261121T094959Z-v27-52ac: variant=v27-high-cardinality-visuals data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T09:52:31Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T09:52:41Z PPU: v27-high-cardinality-visuals is c613573e-80fa-4597-8fae-8cbf73e69fa6, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T09:53:04Z PPU: model size in memory before the refresh: 625.7 MB
2026-11-21T09:53:07Z PPU: trace started (full)
2026-11-21T09:53:07Z PPU: refresh started, request 20046924-4eab-488e-8f8d-015d6ea8b978
2026-11-21T10:03:19Z PPU: refresh refreshed (Completed) 
2026-11-21T10:03:50Z PPU: trace captured 587 events: ProgressReportEnd 555, ExecutionMetrics 22, CommandEnd 10
2026-11-21T10:03:51Z PPU: model size in memory right after the refresh: 700.0 MB
```
