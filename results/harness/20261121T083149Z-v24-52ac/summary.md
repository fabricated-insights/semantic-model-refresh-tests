# Harness run 20261121T083149Z-v24-52ac

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: acb4c248-1b63-48ac-9aa9-7f2a31077223
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,908 MB, Power Query 1,775 MB, duration 13 min, CPU 1,298 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request 238b3fb7-7b95-4bf0-a21d-90f3fa329dd2, 2026-11-21T08:32:59.233 to 2026-11-21T08:46:27.87, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v24-bidirectional on PPU data-10m-v1: refreshed, peak 1,846 MB (2026-11-20T23:24:57Z).
  - Peak change: +62 MB (+3.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 1,908 MB vs 1,963 MB (-55 MB), Power Query 1,775 MB vs 1,837 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: fits (78%); F16 4,494 MB: fits (42%); F32 9,614 MB: fits (20%); F64 24,974 MB: fits (8%); PPU 101,774 MB: fits (2%); F2-csv 2,440 MB: fits (78%); F2-sql 2,440 MB: fits (78%); F64-NE 24,974 MB: fits (8%); F64-NE-csv 24,974 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  396b5678-cec7-4bcd-98dc-b22a8c270567 TabularSequencePoint        783.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        775.4   245.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        766.4   244.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        762.6   244.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        163.1   176.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        160.7   159.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         51.6    31.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         49.0    31.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         44.1    30.4  1679846
                                                  <NA>               Commit         20.3     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.7    19.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.9     0.0        0
```

## Log

```
2026-11-21T08:32:17Z run 20261121T083149Z-v24-52ac: variant=v24-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T08:32:26Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T08:32:38Z PPU: v24-bidirectional is 396b5678-cec7-4bcd-98dc-b22a8c270567, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T08:32:55Z PPU: model size in memory before the refresh: 625.7 MB
2026-11-21T08:32:59Z PPU: trace started (full)
2026-11-21T08:32:59Z PPU: refresh started, request 238b3fb7-7b95-4bf0-a21d-90f3fa329dd2
2026-11-21T08:46:41Z PPU: refresh refreshed (Completed) 
2026-11-21T08:47:12Z PPU: trace captured 587 events: ProgressReportEnd 555, ExecutionMetrics 22, CommandEnd 10
2026-11-21T08:47:13Z PPU: model size in memory right after the refresh: 700.0 MB
```
