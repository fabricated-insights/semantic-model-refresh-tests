# Harness run 20261121T111603Z-v24a-330a

- Task: refresh
- Variant: v24a-second-fact
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 31712287-4530-4eae-a646-4a26fca4ab57
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,098 MB, Power Query 2,418 MB, duration 6 min, CPU 706 s, rows 35,394,453, model 865 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 39a4c59c-9f52-416f-9e9b-e98b9451ea9e, 2026-11-21T11:19:07.54 to 2026-11-21T11:25:20.517, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24a-second-fact on F64 data-10m-v1: refreshed, peak 2,280 MB (2026-11-21T04:46:18Z).
  - Peak change: +818 MB (+35.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 3,098 MB vs 1,649 MB (+1,449 MB), Power Query 2,418 MB vs 1,417 MB, model 865 MB vs 778 MB.
- Model size in memory when the full refresh started: 789 MB. The refresh may use the SKU maximum minus this: 24,811 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,277 MB: OVER (136%); F16 4,331 MB: fits (72%); F32 9,451 MB: fits (33%); F64 24,811 MB: fits (12%); PPU 101,611 MB: fits (3%); F2-csv 2,277 MB: OVER (136%); F2-sql 2,277 MB: OVER (136%); F64-NE 24,811 MB: fits (12%); F64-NE-csv 24,811 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  bf8ceaed-631f-4d6e-8156-09b5c5ce253a TabularSequencePoint        355.2     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        350.8   112.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        347.0   112.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        345.5   112.4 23719935
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh         69.3    30.6        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process         67.7    30.6        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData         67.3    30.5  9887613
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         60.2    68.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         59.1    59.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         27.9    14.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         26.4    14.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         24.2    13.7  1679846
```

## Log

```
2026-11-21T11:18:22Z run 20261121T111603Z-v24a-330a: variant=v24a-second-fact data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T11:18:33Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T11:18:44Z F64: v24a-second-fact is bf8ceaed-631f-4d6e-8156-09b5c5ce253a, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T11:19:07Z F64: model size in memory before the refresh: 789.2 MB
2026-11-21T11:19:07Z F64: refresh started, request 39a4c59c-9f52-416f-9e9b-e98b9451ea9e
2026-11-21T11:25:49Z F64: refresh refreshed (Completed) 
2026-11-21T11:25:49Z F64: monitoring database Monitoring KQL database
2026-11-21T11:26:38Z F64: ExecutionMetrics event found
2026-11-21T11:28:48Z F64: model size in memory right after the refresh: 864.6 MB
```
