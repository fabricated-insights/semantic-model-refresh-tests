# Harness run 20261121T192437Z-v28-52ac

- Task: refresh
- Variant: v28-types-all-text
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 0b416c67-cf84-4890-801c-fb115af83b94
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,253 MB, Power Query 1,575 MB, duration 9 min, CPU 1,157 s, rows 25,506,840, model 657 MB (Backup step in XMLA trace)
- Refresh request de598ec1-68a7-41a3-bc3d-d8b5ba70012e, 2026-11-21T19:25:54.737 to 2026-11-21T19:35:26.563, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v28-types-all-text on PPU data-10m-v1: refreshed, peak 2,409 MB (2026-11-21T10:19:02Z).
  - Peak change: -156 MB (-6.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 2,253 MB vs 1,650 MB (+603 MB), Power Query 1,575 MB vs 1,195 MB, model 657 MB vs 778 MB.
- Model size in memory when the full refresh started: 880 MB. The refresh may use the SKU maximum minus this: 101,520 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,186 MB: OVER (103%); F16 4,240 MB: fits (53%); F32 9,360 MB: fits (24%); F64 24,720 MB: fits (9%); PPU 101,520 MB: fits (2%); F2-csv 2,186 MB: OVER (103%); F2-sql 2,186 MB: OVER (103%); F64-NE 24,720 MB: fits (9%); F64-NE-csv 24,720 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  c247c1bb-bfef-4c45-b306-7b5ea0d8fe26 TabularSequencePoint        554.6     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        518.8   321.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        512.4   321.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        509.3   321.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        141.7   141.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.9    31.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.4    31.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.4    31.4  1679846
                                    Sales.Order Number       TabularRefresh         33.9     0.0        0
                                                  <NA>               Commit         13.7     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.8    19.1        0
                                         Customer.Name       TabularRefresh          7.1     0.0        0
```

## Log

```
2026-11-21T19:25:12Z run 20261121T192437Z-v28-52ac: variant=v28-types-all-text data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T19:25:21Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T19:25:34Z PPU: v28-types-all-text is c247c1bb-bfef-4c45-b306-7b5ea0d8fe26, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T19:25:51Z PPU: model size in memory before the refresh: 879.7 MB
2026-11-21T19:25:54Z PPU: trace started (full)
2026-11-21T19:25:54Z PPU: refresh started, request de598ec1-68a7-41a3-bc3d-d8b5ba70012e
2026-11-21T19:35:36Z PPU: refresh refreshed (Completed) 
2026-11-21T19:36:07Z PPU: trace captured 556 events: ProgressReportEnd 536, ExecutionMetrics 10, CommandEnd 10
2026-11-21T19:36:09Z PPU: model size in memory right after the refresh: 1176.2 MB
```
