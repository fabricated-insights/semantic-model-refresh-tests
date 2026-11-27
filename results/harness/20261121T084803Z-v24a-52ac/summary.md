# Harness run 20261121T084803Z-v24a-52ac

- Task: refresh
- Variant: v24a-second-fact
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: ce7b4fea-fa21-44f3-9f73-d46a56e6f27c
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,264 MB, Power Query 1,913 MB, duration 10 min, CPU 1,247 s, rows 35,394,453, model 1,165 MB (Backup step in XMLA trace)
- Refresh request 03e8faa9-4cda-4da6-a66e-a8e53b86d9de, 2026-11-21T08:51:24.633 to 2026-11-21T09:01:25.927, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v24a-second-fact on PPU data-10m-v1: refreshed, peak 2,395 MB (2026-11-20T23:37:45Z).
  - Peak change: -131 MB (-5.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 2,264 MB vs 1,963 MB (+301 MB), Power Query 1,913 MB vs 1,837 MB, model 1,165 MB vs 778 MB.
- Model size in memory when the full refresh started: 789 MB. The refresh may use the SKU maximum minus this: 101,611 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,277 MB: fits (99%); F16 4,331 MB: fits (52%); F32 9,451 MB: fits (24%); F64 24,811 MB: fits (9%); PPU 101,611 MB: fits (2%); F2-csv 2,277 MB: fits (99%); F2-sql 2,277 MB: fits (99%); F64-NE 24,811 MB: fits (9%); F64-NE-csv 24,811 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  b0358b26-6f81-4c1b-a470-0f781c76b094 TabularSequencePoint        581.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        574.3   187.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        567.5   187.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        563.8   187.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        160.6   172.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        158.8   157.2        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh        118.4    51.4        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process        117.1    51.4        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData        116.2    51.2  9887613
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         51.6    25.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         48.2    25.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         43.3    25.2  1679846
```

## Log

```
2026-11-21T08:50:32Z run 20261121T084803Z-v24a-52ac: variant=v24a-second-fact data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T08:50:42Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T08:50:54Z PPU: v24a-second-fact is b0358b26-6f81-4c1b-a470-0f781c76b094, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T08:51:21Z PPU: model size in memory before the refresh: 789.2 MB
2026-11-21T08:51:24Z PPU: trace started (full)
2026-11-21T08:51:24Z PPU: refresh started, request 03e8faa9-4cda-4da6-a66e-a8e53b86d9de
2026-11-21T09:01:36Z PPU: refresh refreshed (Completed) 
2026-11-21T09:02:10Z PPU: trace captured 691 events: ProgressReportEnd 659, ExecutionMetrics 22, CommandEnd 10
2026-11-21T09:02:24Z PPU: model size in memory right after the refresh: 864.6 MB
```
