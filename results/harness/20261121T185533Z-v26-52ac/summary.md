# Harness run 20261121T185533Z-v26-52ac

- Task: refresh
- Variant: v26-bad-dax
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 01b40987-4006-41ce-adca-ee695a8cce07
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,657 MB, Power Query 1,419 MB, duration 10 min, CPU 1,102 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request ed989205-c6d9-4b2e-bad9-434b094a7b78, 2026-11-21T18:58:41.773 to 2026-11-21T19:09:18.413, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v26-bad-dax on PPU data-10m-v1: refreshed, peak 1,882 MB (2026-11-21T09:49:10Z).
  - Peak change: -225 MB (-12.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 1,657 MB vs 1,650 MB (+7 MB), Power Query 1,419 MB vs 1,195 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: fits (68%); F16 4,494 MB: fits (37%); F32 9,614 MB: fits (17%); F64 24,974 MB: fits (7%); PPU 101,774 MB: fits (2%); F2-csv 2,440 MB: fits (68%); F2-sql 2,440 MB: fits (68%); F64-NE 24,974 MB: fits (7%); F64-NE-csv 24,974 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  2ee61d67-d165-40e2-b3c1-d06e2a600c8e TabularSequencePoint        613.8     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        605.7   214.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        598.1   214.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        594.3   214.2 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        151.8   165.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        149.9   149.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.1    28.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.1    28.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.7    28.0  1679846
                                                  <NA>               Commit         17.9     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.0    19.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          7.6     0.0        0
```

## Log

```
2026-11-21T18:57:55Z run 20261121T185533Z-v26-52ac: variant=v26-bad-dax data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T18:58:04Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T18:58:14Z PPU: v26-bad-dax is 2ee61d67-d165-40e2-b3c1-d06e2a600c8e, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T18:58:38Z PPU: model size in memory before the refresh: 625.7 MB
2026-11-21T18:58:41Z PPU: trace started (full)
2026-11-21T18:58:41Z PPU: refresh started, request ed989205-c6d9-4b2e-bad9-434b094a7b78
2026-11-21T19:09:23Z PPU: refresh refreshed (Completed) 
2026-11-21T19:09:54Z PPU: trace captured 575 events: ProgressReportEnd 555, ExecutionMetrics 10, CommandEnd 10
2026-11-21T19:09:55Z PPU: model size in memory right after the refresh: 700.0 MB
```
