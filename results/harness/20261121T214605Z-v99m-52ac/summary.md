# Harness run 20261121T214605Z-v99m-52ac

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: fd93cbe7-0550-4599-abb7-06ad3985cacb
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,909 MB, Power Query 1,476 MB, duration 11 min, CPU 1,236 s, rows 215,496,424, model 1,102 MB (Backup step in XMLA trace)
- Refresh request 19520572-9ad7-48b0-89f3-e0db483a4592, 2026-11-21T21:47:22.79 to 2026-11-21T21:58:42.603, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99m-baseline-pq on PPU data-10m-v1: refreshed, peak 1,717 MB (2026-11-21T12:47:01Z).
  - Peak change: +192 MB (+11.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 1,909 MB vs 1,650 MB (+259 MB), Power Query 1,476 MB vs 1,195 MB, model 1,102 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,033 MB. The refresh may use the SKU maximum minus this: 101,367 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,033 MB: fits (94%); F16 4,087 MB: fits (47%); F32 9,207 MB: fits (21%); F64 24,567 MB: fits (8%); PPU 101,367 MB: fits (2%); F2-csv 2,033 MB: fits (94%); F2-sql 2,033 MB: fits (94%); F64-NE 24,567 MB: fits (8%); F64-NE-csv 24,567 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  3394eba6-7666-49c7-99a1-cd99723178be TabularSequencePoint        655.7     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        578.2   233.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        570.7   232.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        568.8   232.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        104.4   124.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        101.8   101.7        0
                                Sales.Sales Line Label       TabularRefresh         53.3    53.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         50.4    28.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         48.0    28.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         44.5    28.3  1679846
                                   Sales.Customer Name       TabularRefresh         39.2    34.0        0
                         Sales.Customer Lifetime Sales       TabularRefresh         21.6    16.7        0
```

## Log

```
2026-11-21T21:46:50Z run 20261121T214605Z-v99m-52ac: variant=v99m-baseline-pq data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T21:46:59Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T21:47:01Z PPU: v99m-baseline-pq is 3394eba6-7666-49c7-99a1-cd99723178be, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T21:47:19Z PPU: model size in memory before the refresh: 1033.2 MB
2026-11-21T21:47:22Z PPU: trace started (full)
2026-11-21T21:47:22Z PPU: refresh started, request 19520572-9ad7-48b0-89f3-e0db483a4592
2026-11-21T21:59:04Z PPU: refresh refreshed (Completed) 
2026-11-21T21:59:35Z PPU: trace captured 887 events: ProgressReportEnd 867, ExecutionMetrics 10, CommandEnd 10
2026-11-21T21:59:37Z PPU: model size in memory right after the refresh: 1033.2 MB
```
