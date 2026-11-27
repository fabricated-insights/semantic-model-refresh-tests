# Harness run 20261121T113838Z-v34-52ac

- Task: refresh
- Variant: v34-auto-date-time-no-date-table
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b0c88e55-2332-4768-97d8-2f5391181b7b
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,627 MB, Power Query 2,036 MB, duration 10 min, CPU 1,049 s, rows 25,793,196, model 780 MB (Backup step in XMLA trace)
- Refresh request 34c3aed3-8269-41c8-b6d7-fd85f9d1a1e7, 2026-11-21T11:39:40.18 to 2026-11-21T11:49:55.47, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v34-auto-date-time-no-date-table on PPU data-10m-v1: refreshed, peak 2,571 MB (2026-11-21T02:18:07Z).
  - Peak change: +56 MB (+2.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 2,627 MB vs 1,963 MB (+664 MB), Power Query 2,036 MB vs 1,837 MB, model 780 MB vs 778 MB.
- Model size in memory when the full refresh started: 629 MB. The refresh may use the SKU maximum minus this: 101,771 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,437 MB: OVER (108%); F16 4,491 MB: fits (58%); F32 9,611 MB: fits (27%); F64 24,971 MB: fits (11%); PPU 101,771 MB: fits (3%); F2-csv 2,437 MB: OVER (108%); F2-sql 2,437 MB: OVER (108%); F64-NE 24,971 MB: fits (11%); F64-NE-csv 24,971 MB: fits (11%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  7023f118-b5f8-4a7b-9811-b16c34d32708 TabularSequencePoint        594.3     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        586.9   192.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        580.3   192.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        576.5   192.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        159.7   173.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        157.8   157.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         43.7    24.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         41.4    24.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         37.5    24.2  1679846
                                                  <NA>               Commit         17.0     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.0    20.1        0
                                         Customer.Name       TabularRefresh          7.0     0.0        0
```

## Log

```
2026-11-21T11:39:00Z run 20261121T113838Z-v34-52ac: variant=v34-auto-date-time-no-date-table data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T11:39:09Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T11:39:18Z PPU: v34-auto-date-time-no-date-table is 7023f118-b5f8-4a7b-9811-b16c34d32708, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T11:39:36Z PPU: model size in memory before the refresh: 629.0 MB
2026-11-21T11:39:40Z PPU: trace started (full)
2026-11-21T11:39:40Z PPU: refresh started, request 34c3aed3-8269-41c8-b6d7-fd85f9d1a1e7
2026-11-21T11:50:22Z PPU: refresh refreshed (Completed) 
2026-11-21T11:50:52Z PPU: trace captured 743 events: ProgressReportEnd 723, ExecutionMetrics 10, CommandEnd 10
2026-11-21T11:50:54Z PPU: model size in memory right after the refresh: 703.3 MB
```
