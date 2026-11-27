# Harness run 20261121T003401Z-v28-52ac

- Task: refresh
- Variant: v28-types-all-text
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 2a9bde77-a185-4d54-b90f-f53168ff4929
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,929 MB, Power Query 1,715 MB, duration 9 min, CPU 1,063 s, rows 25,506,840, model 657 MB (Backup step in XMLA trace)
- Refresh request e0828d1d-48b6-4240-84a7-8ee7dd2d09e3, 2026-11-21T00:37:13.78 to 2026-11-21T00:46:16.753, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v28-types-all-text on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 1,929 MB vs 1,841 MB (+88 MB), Power Query 1,715 MB vs 1,709 MB, model 657 MB vs 778 MB.
- Model size in memory when the full refresh started: 96 MB. The refresh may use the SKU maximum minus this: 102,304 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,970 MB: fits (65%); F16 5,024 MB: fits (38%); F32 10,144 MB: fits (19%); F64 25,504 MB: fits (8%); PPU 102,304 MB: fits (2%); F2-csv 2,970 MB: fits (65%); F2-sql 2,970 MB: fits (65%); F64-NE 25,504 MB: fits (8%); F64-NE-csv 25,504 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  c247c1bb-bfef-4c45-b306-7b5ea0d8fe26 TabularSequencePoint        527.3     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        494.1   299.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        487.0   299.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        485.2   299.2 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        103.1   102.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.2    29.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         41.8    29.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.0    29.4  1679846
                                    Sales.Order Number       TabularRefresh         31.3     0.0        0
                                                  <NA>               Commit         12.3     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.3    17.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          7.0     0.0        0
```

## Log

```
2026-11-21T00:36:28Z run 20261121T003401Z-v28-52ac: variant=v28-types-all-text data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T00:36:41Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T00:36:44Z PPU: v28-types-all-text is c247c1bb-bfef-4c45-b306-7b5ea0d8fe26, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:37:10Z PPU: model size in memory before the refresh: 95.8 MB
2026-11-21T00:37:13Z PPU: trace started (full)
2026-11-21T00:37:13Z PPU: refresh started, request e0828d1d-48b6-4240-84a7-8ee7dd2d09e3
2026-11-21T00:46:25Z PPU: refresh refreshed (Completed) 
2026-11-21T00:46:56Z PPU: trace captured 571 events: ProgressReportEnd 537, ExecutionMetrics 23, CommandEnd 11
2026-11-21T00:46:57Z PPU: model size in memory right after the refresh: 1176.2 MB
```
