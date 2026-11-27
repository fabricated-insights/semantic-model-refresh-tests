# Harness run 20261121T100412Z-v28-52ac

- Task: refresh
- Variant: v28-types-all-text
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: f82596ed-1955-426e-a517-9b94732edcc0
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,409 MB, Power Query 1,856 MB, duration 11 min, CPU 1,300 s, rows 25,506,840, model 657 MB (Backup step in XMLA trace)
- Refresh request 3f057725-591d-4d27-8bde-8090bd9f6b33, 2026-11-21T10:07:19.697 to 2026-11-21T10:18:28.13, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v28-types-all-text on PPU data-10m-v1: refreshed, peak 1,929 MB (2026-11-21T00:46:56Z).
  - Peak change: +480 MB (+24.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 2,409 MB vs 1,963 MB (+446 MB), Power Query 1,856 MB vs 1,837 MB, model 657 MB vs 778 MB.
- Model size in memory when the full refresh started: 880 MB. The refresh may use the SKU maximum minus this: 101,520 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,186 MB: OVER (110%); F16 4,240 MB: fits (57%); F32 9,360 MB: fits (26%); F64 24,720 MB: fits (10%); PPU 101,520 MB: fits (2%); F2-csv 2,186 MB: OVER (110%); F2-sql 2,186 MB: OVER (110%); F64-NE 24,720 MB: fits (10%); F64-NE-csv 24,720 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  c247c1bb-bfef-4c45-b306-7b5ea0d8fe26 TabularSequencePoint        650.6     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        612.1   352.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        604.1   352.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        601.6   352.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        140.1   139.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         56.7    33.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.7    33.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         47.8    33.1  1679846
                                    Sales.Order Number       TabularRefresh         36.6     0.0        0
                                                  <NA>               Commit         13.3     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.1    18.8        0
                                         Customer.Name       TabularRefresh          8.1     0.0        0
```

## Log

```
2026-11-21T10:06:29Z run 20261121T100412Z-v28-52ac: variant=v28-types-all-text data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T10:06:38Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T10:06:50Z PPU: v28-types-all-text is c247c1bb-bfef-4c45-b306-7b5ea0d8fe26, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T10:07:16Z PPU: model size in memory before the refresh: 879.7 MB
2026-11-21T10:07:19Z PPU: trace started (full)
2026-11-21T10:07:19Z PPU: refresh started, request 3f057725-591d-4d27-8bde-8090bd9f6b33
2026-11-21T10:18:31Z PPU: refresh refreshed (Completed) 
2026-11-21T10:19:02Z PPU: trace captured 568 events: ProgressReportEnd 536, ExecutionMetrics 22, CommandEnd 10
2026-11-21T10:19:04Z PPU: model size in memory right after the refresh: 1176.2 MB
```
