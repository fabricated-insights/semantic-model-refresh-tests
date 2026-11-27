# Harness run 20261121T145252Z-v00-52ac

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 8ab91d38-41ca-4283-a5c2-750d39d1eeb4
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,650 MB, Power Query 1,195 MB, duration 12 min, CPU 1,189 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request e7fb1a74-b740-43c5-9bd6-639e282d25cb, 2026-11-21T14:54:07.3 to 2026-11-21T15:06:24.43, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v00-baseline on PPU data-10m-v1: refreshed, peak 1,963 MB (2026-11-21T05:38:27Z).
  - Peak change: -313 MB (-15.9%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: fits (68%); F16 4,494 MB: fits (37%); F32 9,614 MB: fits (17%); F64 24,974 MB: fits (7%); PPU 101,774 MB: fits (2%); F2-csv 2,440 MB: fits (68%); F2-sql 2,440 MB: fits (68%); F64-NE 24,974 MB: fits (7%); F64-NE-csv 24,974 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  0eee6936-1906-41cc-ae01-289b0589e4e1 TabularSequencePoint        712.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        703.7   221.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        694.7   221.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        691.1   221.2 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        154.5   167.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        152.2   151.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         56.0    30.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.1    30.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         46.1    30.1  1679846
                                                  <NA>               Commit         21.0     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.8    19.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          9.0     0.0        0
```

## Log

```
2026-11-21T14:53:26Z run 20261121T145252Z-v00-52ac: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T14:53:36Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T14:53:46Z PPU: v00-baseline is 0eee6936-1906-41cc-ae01-289b0589e4e1, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T14:54:03Z PPU: model size in memory before the refresh: 625.7 MB
2026-11-21T14:54:07Z PPU: trace started (full)
2026-11-21T14:54:07Z PPU: refresh started, request e7fb1a74-b740-43c5-9bd6-639e282d25cb
2026-11-21T15:06:49Z PPU: refresh refreshed (Completed) 
2026-11-21T15:07:20Z PPU: trace captured 575 events: ProgressReportEnd 555, ExecutionMetrics 10, CommandEnd 10
2026-11-21T15:07:21Z PPU: model size in memory right after the refresh: 700.0 MB
```
