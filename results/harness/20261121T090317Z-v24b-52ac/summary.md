# Harness run 20261121T090317Z-v24b-52ac

- Task: refresh
- Variant: v24b-second-fact-bidirectional
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 288e02b2-0668-4de8-adfc-9e777a470311
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,059 MB, Power Query 2,353 MB, duration 10 min, CPU 1,306 s, rows 35,394,453, model 1,165 MB (Backup step in XMLA trace)
- Refresh request 1c0f9889-dd0a-4003-b572-e9579a566620, 2026-11-21T09:06:40.567 to 2026-11-21T09:16:56.19, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v24b-second-fact-bidirectional on PPU data-10m-v1: refreshed, peak 2,997 MB (2026-11-20T23:52:21Z).
  - Peak change: +62 MB (+2.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 3,059 MB vs 1,963 MB (+1,096 MB), Power Query 2,353 MB vs 1,837 MB, model 1,165 MB vs 778 MB.
- Model size in memory when the full refresh started: 789 MB. The refresh may use the SKU maximum minus this: 101,611 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,277 MB: OVER (134%); F16 4,331 MB: fits (71%); F32 9,451 MB: fits (32%); F64 24,811 MB: fits (12%); PPU 101,611 MB: fits (3%); F2-csv 2,277 MB: OVER (134%); F2-sql 2,277 MB: OVER (134%); F64-NE 24,811 MB: fits (12%); F64-NE-csv 24,811 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  2b9c7b82-fae8-4534-8106-25e802c59a13 TabularSequencePoint        592.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        585.5   191.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        579.6   191.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        576.0   191.3 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        156.4   169.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        154.6   154.3        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh        143.4    58.3        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process        141.7    58.2        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData        140.6    58.1  9887613
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         57.9    27.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         55.5    27.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         50.5    26.7  1679846
```

## Log

```
2026-11-21T09:05:44Z run 20261121T090317Z-v24b-52ac: variant=v24b-second-fact-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T09:05:58Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T09:06:11Z PPU: v24b-second-fact-bidirectional is 2b9c7b82-fae8-4534-8106-25e802c59a13, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T09:06:37Z PPU: model size in memory before the refresh: 789.2 MB
2026-11-21T09:06:40Z PPU: trace started (full)
2026-11-21T09:06:40Z PPU: refresh started, request 1c0f9889-dd0a-4003-b572-e9579a566620
2026-11-21T09:17:22Z PPU: refresh refreshed (Completed) 
2026-11-21T09:17:53Z PPU: trace captured 691 events: ProgressReportEnd 659, ExecutionMetrics 22, CommandEnd 10
2026-11-21T09:17:54Z PPU: model size in memory right after the refresh: 864.6 MB
```
