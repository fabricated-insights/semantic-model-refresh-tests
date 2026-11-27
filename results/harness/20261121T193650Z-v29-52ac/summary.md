# Harness run 20261121T193650Z-v29-52ac

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 891da78a-2332-4988-b4f0-ac04d65b6cc7
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,986 MB, Power Query 1,771 MB, duration 9 min, CPU 1,042 s, rows 25,506,840, model 656 MB (Backup step in XMLA trace)
- Refresh request 7ee5c320-8c73-4a81-a6e8-cca79b3881d0, 2026-11-21T19:37:57.443 to 2026-11-21T19:46:44.217, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v29-keys-as-text on PPU data-10m-v1: refreshed, peak 1,903 MB (2026-11-21T10:32:56Z).
  - Peak change: +83 MB (+4.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 1,986 MB vs 1,650 MB (+336 MB), Power Query 1,771 MB vs 1,195 MB, model 656 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,148 MB. The refresh may use the SKU maximum minus this: 101,252 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,918 MB: OVER (104%); F16 3,972 MB: fits (50%); F32 9,092 MB: fits (22%); F64 24,452 MB: fits (8%); PPU 101,252 MB: fits (2%); F2-csv 1,918 MB: OVER (104%); F2-sql 1,918 MB: OVER (104%); F64-NE 24,452 MB: fits (8%); F64-NE-csv 24,452 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  b73c5270-73fd-4a15-abcd-c363c7d08602 TabularSequencePoint        512.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        475.3   248.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        466.9   248.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        464.6   248.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        146.4   146.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         44.7    27.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         41.4    27.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         37.2    27.0  1679846
                                    Sales.Order Number       TabularRefresh         35.5     0.0        0
                                                  <NA>               Commit         12.3     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.7    17.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.3     0.0        0
```

## Log

```
2026-11-21T19:37:23Z run 20261121T193650Z-v29-52ac: variant=v29-keys-as-text data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T19:37:35Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T19:37:36Z PPU: v29-keys-as-text is b73c5270-73fd-4a15-abcd-c363c7d08602, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T19:37:53Z PPU: model size in memory before the refresh: 1147.6 MB
2026-11-21T19:37:57Z PPU: trace started (full)
2026-11-21T19:37:57Z PPU: refresh started, request 7ee5c320-8c73-4a81-a6e8-cca79b3881d0
2026-11-21T19:47:09Z PPU: refresh refreshed (Completed) 
2026-11-21T19:47:40Z PPU: trace captured 552 events: ProgressReportEnd 532, ExecutionMetrics 10, CommandEnd 10
2026-11-21T19:47:41Z PPU: model size in memory right after the refresh: 1147.6 MB
```
