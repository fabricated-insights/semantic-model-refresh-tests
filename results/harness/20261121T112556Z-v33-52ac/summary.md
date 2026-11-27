# Harness run 20261121T112556Z-v33-52ac

- Task: refresh
- Variant: v33-auto-date-time
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 31e38659-a93d-457e-b006-d9425660bbb5
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,786 MB, Power Query 1,545 MB, duration 10 min, CPU 1,025 s, rows 25,736,944, model 779 MB (Backup step in XMLA trace)
- Refresh request 94888293-3efb-4d4c-912e-27437f0e22d5, 2026-11-21T11:26:56.437 to 2026-11-21T11:37:16.147, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v33-auto-date-time on PPU data-10m-v1: refreshed, peak 1,854 MB (2026-11-21T02:03:02Z).
  - Peak change: -68 MB (-3.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 1,786 MB vs 1,963 MB (-177 MB), Power Query 1,545 MB vs 1,837 MB, model 779 MB vs 778 MB.
- Model size in memory when the full refresh started: 628 MB. The refresh may use the SKU maximum minus this: 101,772 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,438 MB: fits (73%); F16 4,492 MB: fits (40%); F32 9,612 MB: fits (19%); F64 24,972 MB: fits (7%); PPU 101,772 MB: fits (2%); F2-csv 2,438 MB: fits (73%); F2-sql 2,438 MB: fits (73%); F64-NE 24,972 MB: fits (7%); F64-NE-csv 24,972 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  fbb53e0d-05a8-434a-9ad9-ec2dac2730d7 TabularSequencePoint        597.9     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        589.8   194.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        582.8   194.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        579.8   194.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        127.2   139.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        125.3   125.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.8    26.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.6    26.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.1    25.5  1679846
                                                  <NA>               Commit         17.5     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.4    18.3        0
                                    Sales.Order Number       TabularRefresh          7.3     0.0        0
```

## Log

```
2026-11-21T11:26:18Z run 20261121T112556Z-v33-52ac: variant=v33-auto-date-time data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T11:26:27Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T11:26:36Z PPU: v33-auto-date-time is fbb53e0d-05a8-434a-9ad9-ec2dac2730d7, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T11:26:52Z PPU: model size in memory before the refresh: 628.3 MB
2026-11-21T11:26:56Z PPU: trace started (full)
2026-11-21T11:26:56Z PPU: refresh started, request 94888293-3efb-4d4c-912e-27437f0e22d5
2026-11-21T11:37:38Z PPU: refresh refreshed (Completed) 
2026-11-21T11:38:09Z PPU: trace captured 687 events: ProgressReportEnd 667, ExecutionMetrics 10, CommandEnd 10
2026-11-21T11:38:10Z PPU: model size in memory right after the refresh: 702.7 MB
```
