# Harness run 20261121T044706Z-v24b-330a

- Task: refresh
- Variant: v24b-second-fact-bidirectional
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: c3096fe3-c6d6-4a3d-a910-f0e240ca88fe
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,113 MB, Power Query 1,690 MB, duration 6 min, CPU 683 s, rows 35,394,453, model 865 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request ec8aeea4-ca0a-4baa-9ac4-2bbd98f7a982, 2026-11-21T04:50:00.977 to 2026-11-21T04:56:06.677, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24b-second-fact-bidirectional on F64 data-10m-v1: refreshed, peak 3,041 MB (2026-11-20T22:17:28Z).
  - Peak change: -928 MB (-30.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,113 MB vs 1,842 MB (+271 MB), Power Query 1,690 MB vs 1,706 MB, model 865 MB vs 700 MB.
- Model size in memory when the full refresh started: 865 MB. The refresh may use the SKU maximum minus this: 24,735 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,201 MB: fits (96%); F16 4,255 MB: fits (50%); F32 9,375 MB: fits (23%); F64 24,735 MB: fits (9%); PPU 101,535 MB: fits (2%); F2-csv 2,201 MB: fits (96%); F2-sql 2,201 MB: fits (96%); F64-NE 24,735 MB: fits (9%); F64-NE-csv 24,735 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  a21050a7-7531-4f04-a061-b795aa01fdf7 TabularSequencePoint        347.3     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        343.4   109.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        339.6   109.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        338.3   109.3 23719935
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh         68.5    30.7        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process         67.0    30.7        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData         66.5    30.6  9887613
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         53.2    62.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         52.1    52.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         27.2    13.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         25.2    13.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         22.9    13.6  1679846
```

## Log

```
2026-11-21T04:49:21Z run 20261121T044706Z-v24b-330a: variant=v24b-second-fact-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T04:49:34Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T04:49:36Z F64: v24b-second-fact-bidirectional is a21050a7-7531-4f04-a061-b795aa01fdf7, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T04:50:00Z F64: model size in memory before the refresh: 864.6 MB
2026-11-21T04:50:01Z F64: refresh started, request ec8aeea4-ca0a-4baa-9ac4-2bbd98f7a982
2026-11-21T04:56:12Z F64: refresh refreshed (Completed) 
2026-11-21T04:56:12Z F64: monitoring database Monitoring KQL database
2026-11-21T04:57:47Z F64: ExecutionMetrics event found
2026-11-21T04:59:57Z F64: model size in memory right after the refresh: 864.6 MB
```
