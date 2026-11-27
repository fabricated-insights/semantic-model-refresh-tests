# Harness run 20261121T184317Z-v25-52ac

- Task: refresh
- Variant: v25-many-to-many
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: e4dd7fc8-a6ee-4806-ab0b-142602bdaa67
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,709 MB, Power Query 2,075 MB, duration 10 min, CPU 1,235 s, rows 42,305,300, model 859 MB (Backup step in XMLA trace)
- Refresh request ec176af7-4826-4b06-95b3-31b472708a0f, 2026-11-21T18:44:24.333 to 2026-11-21T18:54:33.25, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v25-many-to-many on PPU data-10m-v1: refreshed, peak 2,309 MB (2026-11-21T09:33:36Z).
  - Peak change: +400 MB (+17.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 2,709 MB vs 1,650 MB (+1,059 MB), Power Query 2,075 MB vs 1,195 MB, model 859 MB vs 778 MB.
- Model size in memory when the full refresh started: 750 MB. The refresh may use the SKU maximum minus this: 101,650 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,316 MB: OVER (117%); F16 4,370 MB: fits (62%); F32 9,490 MB: fits (29%); F64 24,850 MB: fits (11%); PPU 101,650 MB: fits (3%); F2-csv 2,316 MB: OVER (117%); F2-sql 2,316 MB: OVER (117%); F64-NE 24,850 MB: fits (11%); F64-NE-csv 24,850 MB: fits (11%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                                  8e5f1fe2-bf93-4150-9f31-c99850c8b58c TabularSequencePoint        586.2     0.1        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        578.5   195.9        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        570.4   195.8        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        567.6   195.8 23719935
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        137.3   150.3        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        135.5   135.3        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637       TabularRefresh        120.7    71.7        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637              Process        118.8    71.6        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637             ReadData        118.4    71.6 16798460
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         53.1    29.3        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         50.4    29.3        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         45.9    28.8  1679846
```

## Log

```
2026-11-21T18:43:52Z run 20261121T184317Z-v25-52ac: variant=v25-many-to-many data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T18:44:01Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T18:44:02Z PPU: v25-many-to-many is 8e5f1fe2-bf93-4150-9f31-c99850c8b58c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T18:44:20Z PPU: model size in memory before the refresh: 750.1 MB
2026-11-21T18:44:24Z PPU: trace started (full)
2026-11-21T18:44:24Z PPU: refresh started, request ec176af7-4826-4b06-95b3-31b472708a0f
2026-11-21T18:54:36Z PPU: refresh refreshed (Completed) 
2026-11-21T18:55:07Z PPU: trace captured 685 events: ProgressReportEnd 665, ExecutionMetrics 10, CommandEnd 10
2026-11-21T18:55:08Z PPU: model size in memory right after the refresh: 750.1 MB
```
