# Harness run 20261121T015055Z-v33-52ac

- Task: refresh
- Variant: v33-auto-date-time
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 5a0bcd48-9287-48d2-bc38-9059f1318732
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,854 MB, Power Query 1,717 MB, duration 10 min, CPU 1,068 s, rows 25,736,944, model 779 MB (Backup step in XMLA trace)
- Refresh request 0daf0ed7-d748-4646-9319-a76c29670a07, 2026-11-21T01:51:49.877 to 2026-11-21T02:02:08.267, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v33-auto-date-time on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 1,854 MB vs 1,841 MB (+13 MB), Power Query 1,717 MB vs 1,709 MB, model 779 MB vs 778 MB.
- Model size in memory when the full refresh started: 70 MB. The refresh may use the SKU maximum minus this: 102,330 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,996 MB: fits (62%); F16 5,050 MB: fits (37%); F32 10,170 MB: fits (18%); F64 25,530 MB: fits (7%); PPU 102,330 MB: fits (2%); F2-csv 2,996 MB: fits (62%); F2-sql 2,996 MB: fits (62%); F64-NE 25,530 MB: fits (7%); F64-NE-csv 25,530 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  fbb53e0d-05a8-434a-9ad9-ec2dac2730d7 TabularSequencePoint        595.3     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        587.1   197.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        578.2   197.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        574.7   197.3 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        153.3   166.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        151.5   151.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.2    28.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.8    28.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.5    28.2  1679846
                                                  <NA>               Commit         18.8     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.2    18.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.8     0.0        0
```

## Log

```
2026-11-21T01:51:17Z run 20261121T015055Z-v33-52ac: variant=v33-auto-date-time data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T01:51:27Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T01:51:30Z PPU: v33-auto-date-time is fbb53e0d-05a8-434a-9ad9-ec2dac2730d7, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:51:46Z PPU: model size in memory before the refresh: 69.7 MB
2026-11-21T01:51:49Z PPU: trace started (full)
2026-11-21T01:51:50Z PPU: refresh started, request 0daf0ed7-d748-4646-9319-a76c29670a07
2026-11-21T02:02:31Z PPU: refresh refreshed (Completed) 
2026-11-21T02:03:02Z PPU: trace captured 713 events: ProgressReportEnd 668, ExecutionMetrics 34, CommandEnd 11
2026-11-21T02:03:04Z PPU: model size in memory right after the refresh: 702.7 MB
```
