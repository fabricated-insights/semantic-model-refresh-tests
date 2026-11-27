# Harness run 20261120T235247Z-v25-52ac

- Task: refresh
- Variant: v25-many-to-many
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 91b05503-0e43-4865-9477-b89ebae2df00
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,254 MB, Power Query 1,731 MB, duration 10 min, CPU 1,225 s, rows 42,305,300, model 859 MB (Backup step in XMLA trace)
- Refresh request 9d8c24a8-f716-4c12-945f-dca2852c9296, 2026-11-20T23:53:48.383 to 2026-11-21T00:04:18.447, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v25-many-to-many on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 2,254 MB vs 1,841 MB (+413 MB), Power Query 1,731 MB vs 1,709 MB, model 859 MB vs 778 MB.
- Model size in memory when the full refresh started: 71 MB. The refresh may use the SKU maximum minus this: 102,329 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,995 MB: fits (75%); F16 5,049 MB: fits (45%); F32 10,169 MB: fits (22%); F64 25,529 MB: fits (9%); PPU 102,329 MB: fits (2%); F2-csv 2,995 MB: fits (75%); F2-sql 2,995 MB: fits (75%); F64-NE 25,529 MB: fits (9%); F64-NE-csv 25,529 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                                  8e5f1fe2-bf93-4150-9f31-c99850c8b58c TabularSequencePoint        605.6     0.1        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        597.6   190.5        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        589.7   190.5        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        586.9   190.5 23719935
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        134.2   147.0        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        132.2   131.7        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637       TabularRefresh        121.6    63.8        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637              Process        119.8    63.7        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637             ReadData        119.4    63.7 16798460
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         53.0    28.2        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         49.1    28.2        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         45.0    27.7  1679846
```

## Log

```
2026-11-20T23:53:13Z run 20261120T235247Z-v25-52ac: variant=v25-many-to-many data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-20T23:53:23Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T23:53:27Z PPU: v25-many-to-many is 8e5f1fe2-bf93-4150-9f31-c99850c8b58c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:53:44Z PPU: model size in memory before the refresh: 70.6 MB
2026-11-20T23:53:48Z PPU: trace started (full)
2026-11-20T23:53:48Z PPU: refresh started, request 9d8c24a8-f716-4c12-945f-dca2852c9296
2026-11-21T00:04:30Z PPU: refresh refreshed (Completed) 
2026-11-21T00:05:01Z PPU: trace captured 700 events: ProgressReportEnd 666, ExecutionMetrics 23, CommandEnd 11
2026-11-21T00:05:04Z PPU: model size in memory right after the refresh: 750.1 MB
```
