# Harness run 20261120T214801Z-v24a-330a

- Task: refresh
- Variant: v24a-second-fact
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 90dab01f-f589-4d8a-8b96-23201b1b8752
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,900 MB, Power Query 2,202 MB, duration 10 min, CPU 1,250 s, rows 35,394,453, model 865 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 035659a1-efec-4ca2-a37e-8d959de05934, 2026-11-20T21:49:01.84 to 2026-11-20T21:59:25.59, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v24a-second-fact on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 2,900 MB vs 1,841 MB (+1,059 MB), Power Query 2,202 MB vs 1,707 MB, model 865 MB vs 778 MB.
- Model size in memory when the full refresh started: 82 MB. The refresh may use the SKU maximum minus this: 25,518 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,984 MB: fits (97%); F16 5,038 MB: fits (58%); F32 10,158 MB: fits (29%); F64 25,518 MB: fits (11%); PPU 102,318 MB: fits (3%); F2-csv 2,984 MB: fits (97%); F2-sql 2,984 MB: fits (97%); F64-NE 25,518 MB: fits (11%); F64-NE-csv 25,518 MB: fits (11%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  bf8ceaed-631f-4d6e-8156-09b5c5ce253a TabularSequencePoint        600.0     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        592.4   190.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        585.3   190.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        583.0   190.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        142.5   155.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        140.7   140.6        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh        123.6    53.2        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process        114.2    53.1        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData        113.5    53.0  9887613
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.5    27.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         47.1    27.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         43.2    26.8  1679846
```

## Log

```
2026-11-20T21:48:26Z run 20261120T214801Z-v24a-330a: variant=v24a-second-fact data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T21:48:42Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T21:48:46Z F64: v24a-second-fact is bf8ceaed-631f-4d6e-8156-09b5c5ce253a, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T21:49:01Z F64: model size in memory before the refresh: 82.4 MB
2026-11-20T21:49:02Z F64: refresh started, request 035659a1-efec-4ca2-a37e-8d959de05934
2026-11-20T21:59:43Z F64: refresh refreshed (Completed) 
2026-11-20T21:59:44Z F64: monitoring database Monitoring KQL database
2026-11-20T22:01:19Z F64: ExecutionMetrics event found
2026-11-20T22:03:30Z F64: model size in memory right after the refresh: 864.6 MB
```
