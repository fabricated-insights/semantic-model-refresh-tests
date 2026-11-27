# Harness run 20261120T220415Z-v24b-330a

- Task: refresh
- Variant: v24b-second-fact-bidirectional
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 96df1749-3353-4bef-945b-e7f7ee7a5c8b
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,041 MB, Power Query 2,346 MB, duration 6 min, CPU 684 s, rows 35,394,453, model 865 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request d370765a-9062-48bf-a859-81843aeca175, 2026-11-20T22:07:33.423 to 2026-11-20T22:13:43.367, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v24b-second-fact-bidirectional on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 3,041 MB vs 1,841 MB (+1,200 MB), Power Query 2,346 MB vs 1,707 MB, model 865 MB vs 778 MB.
- Model size in memory when the full refresh started: 82 MB. The refresh may use the SKU maximum minus this: 25,518 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,984 MB: OVER (102%); F16 5,038 MB: fits (60%); F32 10,158 MB: fits (30%); F64 25,518 MB: fits (12%); PPU 102,318 MB: fits (3%); F2-csv 2,984 MB: OVER (102%); F2-sql 2,984 MB: OVER (102%); F64-NE 25,518 MB: fits (12%); F64-NE-csv 25,518 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  a21050a7-7531-4f04-a061-b795aa01fdf7 TabularSequencePoint        351.8     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        347.9   110.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        341.6   110.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        340.3   110.3 23719935
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh         69.8    29.2        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process         68.2    29.2        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData         67.7    29.1  9887613
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         57.3    65.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         56.1    56.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         28.9    13.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         25.4    13.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         23.2    12.9  1679846
```

## Log

```
2026-11-20T22:06:51Z run 20261120T220415Z-v24b-330a: variant=v24b-second-fact-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T22:07:04Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T22:07:07Z F64: v24b-second-fact-bidirectional is a21050a7-7531-4f04-a061-b795aa01fdf7, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:07:33Z F64: model size in memory before the refresh: 82.4 MB
2026-11-20T22:07:33Z F64: refresh started, request d370765a-9062-48bf-a859-81843aeca175
2026-11-20T22:13:44Z F64: refresh refreshed (Completed) 
2026-11-20T22:13:45Z F64: monitoring database Monitoring KQL database
2026-11-20T22:15:20Z F64: ExecutionMetrics event found
2026-11-20T22:17:30Z F64: model size in memory right after the refresh: 864.6 MB
```
