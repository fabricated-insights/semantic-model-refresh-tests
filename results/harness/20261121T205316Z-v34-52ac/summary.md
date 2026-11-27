# Harness run 20261121T205316Z-v34-52ac

- Task: refresh
- Variant: v34-auto-date-time-no-date-table
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: cf19aa74-e9b8-4011-af94-f96d6b804cd5
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,790 MB, Power Query 1,416 MB, duration 10 min, CPU 1,026 s, rows 25,793,196, model 780 MB (Backup step in XMLA trace)
- Refresh request 08943fb5-31c6-4c24-9d88-30bdea5578a6, 2026-11-21T20:54:23.65 to 2026-11-21T21:04:17.473, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v34-auto-date-time-no-date-table on PPU data-10m-v1: refreshed, peak 2,627 MB (2026-11-21T11:50:52Z).
  - Peak change: -837 MB (-31.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 1,790 MB vs 1,650 MB (+140 MB), Power Query 1,416 MB vs 1,195 MB, model 780 MB vs 778 MB.
- Model size in memory when the full refresh started: 703 MB. The refresh may use the SKU maximum minus this: 101,697 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,363 MB: fits (76%); F16 4,417 MB: fits (41%); F32 9,537 MB: fits (19%); F64 24,897 MB: fits (7%); PPU 101,697 MB: fits (2%); F2-csv 2,363 MB: fits (76%); F2-sql 2,363 MB: fits (76%); F64-NE 24,897 MB: fits (7%); F64-NE-csv 24,897 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  7023f118-b5f8-4a7b-9811-b16c34d32708 TabularSequencePoint        574.2     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        566.5   185.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        559.9   185.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        556.3   185.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        155.8   168.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        154.1   154.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.0    24.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.9    24.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.1    24.2  1679846
                                                  <NA>               Commit         15.5     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.7    16.1        0
                                    Sales.Order Number       TabularRefresh          6.8     0.0        0
```

## Log

```
2026-11-21T20:53:51Z run 20261121T205316Z-v34-52ac: variant=v34-auto-date-time-no-date-table data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T20:54:01Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T20:54:03Z PPU: v34-auto-date-time-no-date-table is 7023f118-b5f8-4a7b-9811-b16c34d32708, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T20:54:20Z PPU: model size in memory before the refresh: 703.3 MB
2026-11-21T20:54:23Z PPU: trace started (full)
2026-11-21T20:54:23Z PPU: refresh started, request 08943fb5-31c6-4c24-9d88-30bdea5578a6
2026-11-21T21:04:35Z PPU: refresh refreshed (Completed) 
2026-11-21T21:05:06Z PPU: trace captured 743 events: ProgressReportEnd 723, ExecutionMetrics 10, CommandEnd 10
2026-11-21T21:05:07Z PPU: model size in memory right after the refresh: 703.3 MB
```
