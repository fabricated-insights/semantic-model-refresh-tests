# Harness run 20261121T091831Z-v25-52ac

- Task: refresh
- Variant: v25-many-to-many
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 7d80d626-7f1f-42f6-8003-470feaacd726
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,309 MB, Power Query 2,177 MB, duration 11 min, CPU 1,350 s, rows 42,305,300, model 859 MB (Backup step in XMLA trace)
- Refresh request 2225a50e-79a4-4c1d-bf3a-d74db20d8486, 2026-11-21T09:21:23.777 to 2026-11-21T09:32:50.607, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v25-many-to-many on PPU data-10m-v1: refreshed, peak 2,254 MB (2026-11-21T00:05:01Z).
  - Peak change: +55 MB (+2.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 2,309 MB vs 1,963 MB (+346 MB), Power Query 2,177 MB vs 1,837 MB, model 859 MB vs 778 MB.
- Model size in memory when the full refresh started: 675 MB. The refresh may use the SKU maximum minus this: 101,725 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,391 MB: fits (97%); F16 4,445 MB: fits (52%); F32 9,565 MB: fits (24%); F64 24,925 MB: fits (9%); PPU 101,725 MB: fits (2%); F2-csv 2,391 MB: fits (97%); F2-sql 2,391 MB: fits (97%); F64-NE 24,925 MB: fits (9%); F64-NE-csv 24,925 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                                  8e5f1fe2-bf93-4150-9f31-c99850c8b58c TabularSequencePoint        659.8     0.1        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        650.3   204.4        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        640.9   204.4        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        637.6   204.4 23719935
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        142.2   154.3        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637       TabularRefresh        142.0    70.2        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        140.1   140.0        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637              Process        137.6    70.1        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637             ReadData        137.2    70.1 16798460
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         66.7    28.8        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         56.2    28.8        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         51.9    28.3  1679846
```

## Log

```
2026-11-21T09:20:37Z run 20261121T091831Z-v25-52ac: variant=v25-many-to-many data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T09:20:44Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T09:20:55Z PPU: v25-many-to-many is 8e5f1fe2-bf93-4150-9f31-c99850c8b58c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T09:21:20Z PPU: model size in memory before the refresh: 674.8 MB
2026-11-21T09:21:23Z PPU: trace started (full)
2026-11-21T09:21:23Z PPU: refresh started, request 2225a50e-79a4-4c1d-bf3a-d74db20d8486
2026-11-21T09:33:05Z PPU: refresh refreshed (Completed) 
2026-11-21T09:33:36Z PPU: trace captured 697 events: ProgressReportEnd 665, ExecutionMetrics 22, CommandEnd 10
2026-11-21T09:33:38Z PPU: model size in memory right after the refresh: 750.1 MB
```
