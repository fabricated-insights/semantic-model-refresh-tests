# Harness run 20261121T191048Z-v27-52ac

- Task: refresh
- Variant: v27-high-cardinality-visuals
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 1e87bc7e-8d66-49ff-adb1-a63facc10b35
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,082 MB, Power Query 2,496 MB, duration 9 min, CPU 968 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request 5925c6f0-1590-463b-b39e-713ace32c9d5, 2026-11-21T19:13:42.53 to 2026-11-21T19:23:09.993, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v27-high-cardinality-visuals on PPU data-10m-v1: refreshed, peak 1,651 MB (2026-11-21T10:03:50Z).
  - Peak change: +1,431 MB (+86.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 3,082 MB vs 1,650 MB (+1,432 MB), Power Query 2,496 MB vs 1,195 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 101,700 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: OVER (130%); F16 4,420 MB: fits (70%); F32 9,540 MB: fits (32%); F64 24,900 MB: fits (12%); PPU 101,700 MB: fits (3%); F2-csv 2,366 MB: OVER (130%); F2-sql 2,366 MB: OVER (130%); F64-NE 24,900 MB: fits (12%); F64-NE-csv 24,900 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  c613573e-80fa-4597-8fae-8cbf73e69fa6 TabularSequencePoint        548.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        541.0   178.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        534.4   178.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        532.0   178.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        139.7   152.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        137.9   137.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         44.0    24.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         41.6    24.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         37.6    23.9  1679846
                                                  <NA>               Commit         14.8     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.0    17.9        0
                                         Customer.Name       TabularRefresh          6.8     0.0        0
```

## Log

```
2026-11-21T19:13:04Z run 20261121T191048Z-v27-52ac: variant=v27-high-cardinality-visuals data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T19:13:13Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T19:13:14Z PPU: v27-high-cardinality-visuals is c613573e-80fa-4597-8fae-8cbf73e69fa6, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T19:13:39Z PPU: model size in memory before the refresh: 700.0 MB
2026-11-21T19:13:42Z PPU: trace started (full)
2026-11-21T19:13:42Z PPU: refresh started, request 5925c6f0-1590-463b-b39e-713ace32c9d5
2026-11-21T19:23:24Z PPU: refresh refreshed (Completed) 
2026-11-21T19:23:55Z PPU: trace captured 575 events: ProgressReportEnd 555, ExecutionMetrics 10, CommandEnd 10
2026-11-21T19:23:56Z PPU: model size in memory right after the refresh: 700.0 MB
```
