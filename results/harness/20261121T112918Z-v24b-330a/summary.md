# Harness run 20261121T112918Z-v24b-330a

- Task: refresh
- Variant: v24b-second-fact-bidirectional
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 23945d06-7d29-4c85-bdd6-dfa5328cb3c0
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,861 MB, Power Query 2,151 MB, duration 6 min, CPU 712 s, rows 35,394,453, model 865 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request cb6e38bc-cdf8-4aab-81cd-20ce466a2355, 2026-11-21T11:31:58.347 to 2026-11-21T11:38:18.747, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24b-second-fact-bidirectional on F64 data-10m-v1: refreshed, peak 2,113 MB (2026-11-21T04:59:55Z).
  - Peak change: +748 MB (+35.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 2,861 MB vs 1,649 MB (+1,212 MB), Power Query 2,151 MB vs 1,417 MB, model 865 MB vs 778 MB.
- Model size in memory when the full refresh started: 865 MB. The refresh may use the SKU maximum minus this: 24,735 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,201 MB: OVER (130%); F16 4,255 MB: fits (67%); F32 9,375 MB: fits (31%); F64 24,735 MB: fits (12%); PPU 101,535 MB: fits (3%); F2-csv 2,201 MB: OVER (130%); F2-sql 2,201 MB: OVER (130%); F64-NE 24,735 MB: fits (12%); F64-NE-csv 24,735 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  a21050a7-7531-4f04-a061-b795aa01fdf7 TabularSequencePoint        363.1     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        358.9   110.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        355.9   110.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        354.9   110.1 23719935
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh         73.3    30.6        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process         72.3    30.6        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData         71.8    30.5  9887613
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         57.8    66.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         56.7    56.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         26.7    13.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         25.5    13.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         23.0    13.3  1679846
```

## Log

```
2026-11-21T11:31:21Z run 20261121T112918Z-v24b-330a: variant=v24b-second-fact-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T11:31:34Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T11:31:36Z F64: v24b-second-fact-bidirectional is a21050a7-7531-4f04-a061-b795aa01fdf7, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T11:31:58Z F64: model size in memory before the refresh: 864.6 MB
2026-11-21T11:31:58Z F64: refresh started, request cb6e38bc-cdf8-4aab-81cd-20ce466a2355
2026-11-21T11:38:39Z F64: refresh refreshed (Completed) 
2026-11-21T11:38:40Z F64: monitoring database Monitoring KQL database
2026-11-21T11:40:15Z F64: ExecutionMetrics event found
2026-11-21T11:42:26Z F64: model size in memory right after the refresh: 864.6 MB
```
