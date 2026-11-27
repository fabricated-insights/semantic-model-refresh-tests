# Harness run 20261121T053905Z-v18-52ac

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 4f442729-eaa1-4aeb-98c8-95ff77e98465
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,677 MB, Power Query 3,098 MB, duration 12 min, CPU 1,316 s, rows 25,507,430, model 778 MB (Backup step in XMLA trace)
- Refresh request 3c4ec12a-5bff-441a-89e2-cb2df34bf12f, 2026-11-21T05:40:13.477 to 2026-11-21T05:52:16.047, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on PPU data-10m-v1: refreshed, peak 2,598 MB (2026-11-20T20:30:22Z).
  - Peak change: +1,079 MB (+41.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 3,677 MB vs 1,963 MB (+1,714 MB), Power Query 3,098 MB vs 1,837 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 101,700 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: OVER (155%); F16 4,420 MB: fits (83%); F32 9,540 MB: fits (39%); F64 24,900 MB: fits (15%); PPU 101,700 MB: fits (4%); F2-csv 2,366 MB: OVER (155%); F2-sql 2,366 MB: OVER (155%); F64-NE 24,900 MB: fits (15%); F64-NE-csv 24,900 MB: fits (15%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  5f501e01-52ef-4e24-81c1-aa3cafd4c095 TabularSequencePoint        702.8     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        695.2   210.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        686.8   210.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        684.0   210.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        136.3   148.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        134.1   133.6        0
                 Store Year Summary.Store Year Summary       TabularRefresh        130.1     0.1        0
                 Store Year Summary.Store Year Summary           ExecuteSql        129.9     0.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         74.6    41.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         71.3    41.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         66.7    40.5  1679846
                                                  <NA>               Commit         17.0     0.0     <NA>
```

## Log

```
2026-11-21T05:39:40Z run 20261121T053905Z-v18-52ac: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T05:39:51Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T05:39:52Z PPU: v18-pq-10m-summary is 5f501e01-52ef-4e24-81c1-aa3cafd4c095, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T05:40:09Z PPU: model size in memory before the refresh: 700.0 MB
2026-11-21T05:40:13Z PPU: trace started (full)
2026-11-21T05:40:13Z PPU: refresh started, request 3c4ec12a-5bff-441a-89e2-cb2df34bf12f
2026-11-21T05:52:25Z PPU: refresh refreshed (Completed) 
2026-11-21T05:52:56Z PPU: trace captured 605 events: ProgressReportEnd 573, ExecutionMetrics 22, CommandEnd 10
2026-11-21T05:52:58Z PPU: model size in memory right after the refresh: 700.0 MB
```
