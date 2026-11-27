# Harness run 20261121T203932Z-v33-52ac

- Task: refresh
- Variant: v33-auto-date-time
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 1147d6ff-c4e7-4036-b6ae-431226a1136c
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,405 MB, Power Query 1,816 MB, duration 11 min, CPU 1,088 s, rows 25,736,944, model 779 MB (Backup step in XMLA trace)
- Refresh request 4b364e49-4ec8-4645-aae5-7c344c2d6c41, 2026-11-21T20:40:35.253 to 2026-11-21T20:51:30.153, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v33-auto-date-time on PPU data-10m-v1: refreshed, peak 1,786 MB (2026-11-21T11:38:09Z).
  - Peak change: +619 MB (+34.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 2,405 MB vs 1,650 MB (+755 MB), Power Query 1,816 MB vs 1,195 MB, model 779 MB vs 778 MB.
- Model size in memory when the full refresh started: 703 MB. The refresh may use the SKU maximum minus this: 101,697 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,363 MB: OVER (102%); F16 4,417 MB: fits (54%); F32 9,537 MB: fits (25%); F64 24,897 MB: fits (10%); PPU 101,697 MB: fits (2%); F2-csv 2,363 MB: OVER (102%); F2-sql 2,363 MB: OVER (102%); F64-NE 24,897 MB: fits (10%); F64-NE-csv 24,897 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  fbb53e0d-05a8-434a-9ad9-ec2dac2730d7 TabularSequencePoint        634.3     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        625.8   202.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        618.6   202.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        615.6   202.0 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        128.8   141.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        127.0   126.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         55.4    29.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         52.7    29.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         48.8    28.5  1679846
                                                  <NA>               Commit         17.6     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.2    18.1        0
                                         Customer.Name       TabularRefresh          7.9     0.0        0
```

## Log

```
2026-11-21T20:40:03Z run 20261121T203932Z-v33-52ac: variant=v33-auto-date-time data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T20:40:12Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T20:40:13Z PPU: v33-auto-date-time is fbb53e0d-05a8-434a-9ad9-ec2dac2730d7, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T20:40:31Z PPU: model size in memory before the refresh: 702.7 MB
2026-11-21T20:40:35Z PPU: trace started (full)
2026-11-21T20:40:35Z PPU: refresh started, request 4b364e49-4ec8-4645-aae5-7c344c2d6c41
2026-11-21T20:51:47Z PPU: refresh refreshed (Completed) 
2026-11-21T20:52:18Z PPU: trace captured 687 events: ProgressReportEnd 667, ExecutionMetrics 10, CommandEnd 10
2026-11-21T20:52:19Z PPU: model size in memory right after the refresh: 702.7 MB
```
