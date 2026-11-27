# Harness run 20261121T020342Z-v34-52ac

- Task: refresh
- Variant: v34-auto-date-time-no-date-table
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 56968bdc-a406-4581-a3c4-523f4d855fa5
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,571 MB, Power Query 1,985 MB, duration 9 min, CPU 994 s, rows 25,793,196, model 780 MB (Backup step in XMLA trace)
- Refresh request deecb886-1e27-4bc1-9d4a-a8d83a337fd4, 2026-11-21T02:07:54.477 to 2026-11-21T02:17:32.49, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v34-auto-date-time-no-date-table on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 2,571 MB vs 1,841 MB (+730 MB), Power Query 1,985 MB vs 1,709 MB, model 780 MB vs 778 MB.
- Model size in memory when the full refresh started: 70 MB. The refresh may use the SKU maximum minus this: 102,330 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,996 MB: fits (86%); F16 5,050 MB: fits (51%); F32 10,170 MB: fits (25%); F64 25,530 MB: fits (10%); PPU 102,330 MB: fits (3%); F2-csv 2,996 MB: fits (86%); F2-sql 2,996 MB: fits (86%); F64-NE 25,530 MB: fits (10%); F64-NE-csv 25,530 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  7023f118-b5f8-4a7b-9811-b16c34d32708 TabularSequencePoint        558.6     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        551.1   199.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        538.4   199.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        535.7   199.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        133.2   145.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        131.6   131.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.2    25.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.6    25.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.1    25.1  1679846
                                                  <NA>               Commit         16.9     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         12.5     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.4    16.6        0
```

## Log

```
2026-11-21T02:07:03Z run 20261121T020342Z-v34-52ac: variant=v34-auto-date-time-no-date-table data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T02:07:14Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T02:07:16Z PPU: v34-auto-date-time-no-date-table is 7023f118-b5f8-4a7b-9811-b16c34d32708, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T02:07:50Z PPU: model size in memory before the refresh: 70.3 MB
2026-11-21T02:07:54Z PPU: trace started (full)
2026-11-21T02:07:54Z PPU: refresh started, request deecb886-1e27-4bc1-9d4a-a8d83a337fd4
2026-11-21T02:17:36Z PPU: refresh refreshed (Completed) 
2026-11-21T02:18:07Z PPU: trace captured 769 events: ProgressReportEnd 724, ExecutionMetrics 34, CommandEnd 11
2026-11-21T02:18:08Z PPU: model size in memory right after the refresh: 703.3 MB
```
