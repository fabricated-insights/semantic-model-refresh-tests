# Harness run 20261121T052250Z-v00-52ac

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 036b91b3-be58-4f9d-8f62-d7194656b521
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,963 MB, Power Query 1,837 MB, duration 12 min, CPU 1,176 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request fd361ddd-73fc-4490-982a-275e4be59721, 2026-11-21T05:25:44.35 to 2026-11-21T05:37:47.997, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v00-baseline on PPU data-10m-v1: refreshed, peak 1,841 MB (2026-11-20T20:18:09Z).
  - Peak change: +122 MB (+6.6%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 101,700 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (83%); F16 4,420 MB: fits (44%); F32 9,540 MB: fits (21%); F64 24,900 MB: fits (8%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (83%); F2-sql 2,366 MB: fits (83%); F64-NE 24,900 MB: fits (8%); F64-NE-csv 24,900 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  0eee6936-1906-41cc-ae01-289b0589e4e1 TabularSequencePoint        699.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        690.9   214.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        681.9   214.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        678.3   214.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        140.6   152.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        138.6   138.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         58.9    30.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         54.2    30.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         47.8    29.5  1679846
                                                  <NA>               Commit         20.1     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.7    18.5        0
                                         Customer.Name       TabularRefresh          9.0     0.0        0
```

## Log

```
2026-11-21T05:25:05Z run 20261121T052250Z-v00-52ac: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T05:25:15Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T05:25:17Z PPU: v00-baseline is 0eee6936-1906-41cc-ae01-289b0589e4e1, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T05:25:40Z PPU: model size in memory before the refresh: 700.0 MB
2026-11-21T05:25:44Z PPU: trace started (full)
2026-11-21T05:25:44Z PPU: refresh started, request fd361ddd-73fc-4490-982a-275e4be59721
2026-11-21T05:37:56Z PPU: refresh refreshed (Completed) 
2026-11-21T05:38:27Z PPU: trace captured 587 events: ProgressReportEnd 555, ExecutionMetrics 22, CommandEnd 10
2026-11-21T05:38:28Z PPU: model size in memory right after the refresh: 700.0 MB
```
