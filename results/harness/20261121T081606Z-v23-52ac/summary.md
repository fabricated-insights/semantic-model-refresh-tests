# Harness run 20261121T081606Z-v23-52ac

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 4a8afd3a-0cdd-4e94-85b4-e094655f6978
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 13,321 MB, Power Query 1,713 MB, duration 12 min, CPU 1,428 s, rows 75,922,895, model 1,833 MB (Backup step in XMLA trace)
- Refresh request 3d979fd9-921a-44c1-9c7a-f10288c38f26, 2026-11-21T08:17:24.533 to 2026-11-21T08:30:36.393, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on PPU data-10m-v1: refreshed, peak 13,315 MB (2026-11-20T23:09:10Z).
  - Peak change: +6 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 13,321 MB vs 1,963 MB (+11,358 MB), Power Query 1,713 MB vs 1,837 MB, model 1,833 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,383 MB. The refresh may use the SKU maximum minus this: 101,017 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,683 MB: OVER (792%); F16 3,737 MB: OVER (357%); F32 8,857 MB: OVER (150%); F64 24,217 MB: fits (55%); PPU 101,017 MB: fits (13%); F2-csv 1,683 MB: OVER (792%); F2-sql 1,683 MB: OVER (792%); F64-NE 24,217 MB: fits (55%); F64-NE-csv 24,217 MB: fits (55%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  316478cf-dbf2-484e-9234-3f1cb86faffd TabularSequencePoint        746.4     2.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        566.3   182.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        558.3   182.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        555.2   182.9 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        163.3   127.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        135.0   147.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        133.1   133.1        0
                                 Sales Copy.Sales Copy              Process        106.6   103.1        0
                                 Sales Copy.Sales Copy             ReadData        103.6   103.1 23719935
                           Sales Summary.Sales Summary       TabularRefresh         98.1    61.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         47.7    27.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.9    27.0        0
```

## Log

```
2026-11-21T08:16:52Z run 20261121T081606Z-v23-52ac: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T08:17:02Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T08:17:03Z PPU: v23-dax-calc-tables is 316478cf-dbf2-484e-9234-3f1cb86faffd, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T08:17:20Z PPU: model size in memory before the refresh: 1383.4 MB
2026-11-21T08:17:24Z PPU: trace started (full)
2026-11-21T08:17:24Z PPU: refresh started, request 3d979fd9-921a-44c1-9c7a-f10288c38f26
2026-11-21T08:30:36Z PPU: refresh refreshed (Completed) 
2026-11-21T08:31:07Z PPU: trace captured 1364 events: ProgressReportEnd 1332, ExecutionMetrics 22, CommandEnd 10
2026-11-21T08:31:09Z PPU: model size in memory right after the refresh: 1382.3 MB
```
