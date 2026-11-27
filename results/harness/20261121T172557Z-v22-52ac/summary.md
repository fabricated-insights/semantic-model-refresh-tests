# Harness run 20261121T172557Z-v22-52ac

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: df5bd0af-19dd-4b59-87ab-b93afe27153e
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,543 MB, Power Query 1,890 MB, duration 11 min, CPU 1,215 s, rows 215,266,320, model 1,101 MB (Backup step in XMLA trace)
- Refresh request cae93eb5-77d4-42d3-ba1c-b8248ce74136, 2026-11-21T17:29:40.897 to 2026-11-21T17:41:08.363, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on PPU data-10m-v1: refreshed, peak 2,009 MB (2026-11-21T08:15:24Z).
  - Peak change: +534 MB (+26.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 2,543 MB vs 1,650 MB (+893 MB), Power Query 1,890 MB vs 1,195 MB, model 1,101 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 101,370 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,036 MB: OVER (125%); F16 4,090 MB: fits (62%); F32 9,210 MB: fits (28%); F64 24,570 MB: fits (10%); PPU 101,370 MB: fits (3%); F2-csv 2,036 MB: OVER (125%); F2-sql 2,036 MB: OVER (125%); F64-NE 24,570 MB: fits (10%); F64-NE-csv 24,570 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  f04681eb-fd6e-44c2-902a-dad6c2273007 TabularSequencePoint        663.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        587.4   202.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        581.0   202.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        578.3   202.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        119.1   138.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        116.5   116.2        0
                                Sales.Sales Line Label       TabularRefresh         55.2    54.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         51.3    26.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         49.1    26.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         44.4    25.8  1679846
                                   Sales.Customer Name       TabularRefresh         39.0    32.7        0
                                                  <NA>               Commit         22.6     0.0     <NA>
```

## Log

```
2026-11-21T17:28:57Z run 20261121T172557Z-v22-52ac: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T17:29:08Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T17:29:09Z PPU: v22-dax-calc-columns is f04681eb-fd6e-44c2-902a-dad6c2273007, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T17:29:37Z PPU: model size in memory before the refresh: 1030.5 MB
2026-11-21T17:29:40Z PPU: trace started (full)
2026-11-21T17:29:41Z PPU: refresh started, request cae93eb5-77d4-42d3-ba1c-b8248ce74136
2026-11-21T17:41:23Z PPU: refresh refreshed (Completed) 
2026-11-21T17:41:54Z PPU: trace captured 775 events: ProgressReportEnd 755, ExecutionMetrics 10, CommandEnd 10
2026-11-21T17:41:55Z PPU: model size in memory right after the refresh: 1030.5 MB
```
