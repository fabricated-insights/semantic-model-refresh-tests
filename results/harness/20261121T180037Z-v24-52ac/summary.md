# Harness run 20261121T180037Z-v24-52ac

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 7b0737ac-e79e-4067-865e-0ec78dadda80
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,841 MB, Power Query 1,713 MB, duration 11 min, CPU 1,112 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request ee01e97f-3edf-45a9-858e-edbe877d4740, 2026-11-21T18:04:46.6 to 2026-11-21T18:15:40.36, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v24-bidirectional on PPU data-10m-v1: refreshed, peak 1,908 MB (2026-11-21T08:47:12Z).
  - Peak change: -67 MB (-3.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 1,841 MB vs 1,650 MB (+191 MB), Power Query 1,713 MB vs 1,195 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: fits (75%); F16 4,494 MB: fits (41%); F32 9,614 MB: fits (19%); F64 24,974 MB: fits (7%); PPU 101,774 MB: fits (2%); F2-csv 2,440 MB: fits (75%); F2-sql 2,440 MB: fits (75%); F64-NE 24,974 MB: fits (7%); F64-NE-csv 24,974 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  396b5678-cec7-4bcd-98dc-b22a8c270567 TabularSequencePoint        633.8     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        625.9   205.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        616.1   205.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        612.6   205.2 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        153.0   165.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        150.9   150.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         56.2    30.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.3    30.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         46.4    30.2  1679846
                                                  <NA>               Commit         18.2     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.9    18.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          9.7     0.0        0
```

## Log

```
2026-11-21T18:03:56Z run 20261121T180037Z-v24-52ac: variant=v24-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T18:04:06Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T18:04:16Z PPU: v24-bidirectional is 396b5678-cec7-4bcd-98dc-b22a8c270567, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T18:04:43Z PPU: model size in memory before the refresh: 625.7 MB
2026-11-21T18:04:46Z PPU: trace started (full)
2026-11-21T18:04:46Z PPU: refresh started, request ee01e97f-3edf-45a9-858e-edbe877d4740
2026-11-21T18:15:58Z PPU: refresh refreshed (Completed) 
2026-11-21T18:16:29Z PPU: trace captured 575 events: ProgressReportEnd 555, ExecutionMetrics 10, CommandEnd 10
2026-11-21T18:16:30Z PPU: model size in memory right after the refresh: 700.0 MB
```
