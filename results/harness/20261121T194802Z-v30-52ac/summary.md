# Harness run 20261121T194802Z-v30-52ac

- Task: refresh
- Variant: v30-double-instead-of-fixed
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 1b2c0370-e6c5-4a6d-998d-25f8e34ee384
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,472 MB, Power Query 1,885 MB, duration 8 min, CPU 960 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request 6ab8ef07-197f-48b3-bcf3-980b31df2c24, 2026-11-21T19:51:40.72 to 2026-11-21T20:00:33.76, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v30-double-instead-of-fixed on PPU data-10m-v1: refreshed, peak 2,511 MB (2026-11-21T10:45:04Z).
  - Peak change: -39 MB (-1.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 2,472 MB vs 1,650 MB (+822 MB), Power Query 1,885 MB vs 1,195 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: OVER (101%); F16 4,494 MB: fits (55%); F32 9,614 MB: fits (26%); F64 24,974 MB: fits (10%); PPU 101,774 MB: fits (2%); F2-csv 2,440 MB: OVER (101%); F2-sql 2,440 MB: OVER (101%); F64-NE 24,974 MB: fits (10%); F64-NE-csv 24,974 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  9e47cacd-824d-4e24-8998-6f639088fddf TabularSequencePoint        503.5     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        496.2   200.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        490.0   200.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        488.2   200.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        125.9   139.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        123.9   123.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         52.5    30.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         49.9    30.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         45.2    30.0  1679846
                                                  <NA>               Commit         27.1     0.0     <NA>
                                         Customer.Name       TabularRefresh         12.7     0.0        0
                                      Customer.Address       TabularRefresh         10.6     0.0        0
```

## Log

```
2026-11-21T19:50:49Z run 20261121T194802Z-v30-52ac: variant=v30-double-instead-of-fixed data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T19:51:00Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T19:51:10Z PPU: v30-double-instead-of-fixed is 9e47cacd-824d-4e24-8998-6f639088fddf, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T19:51:37Z PPU: model size in memory before the refresh: 626.3 MB
2026-11-21T19:51:40Z PPU: trace started (full)
2026-11-21T19:51:40Z PPU: refresh started, request 6ab8ef07-197f-48b3-bcf3-980b31df2c24
2026-11-21T20:00:52Z PPU: refresh refreshed (Completed) 
2026-11-21T20:01:23Z PPU: trace captured 575 events: ProgressReportEnd 555, ExecutionMetrics 10, CommandEnd 10
2026-11-21T20:01:24Z PPU: model size in memory right after the refresh: 700.7 MB
```
