# Harness run 20261120T210147Z-v22-330a

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: d7a0adfd-3b21-4b6a-977e-3329dbe5d94f
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,443 MB, Power Query 1,789 MB, duration 11 min, CPU 1,268 s, rows 215,266,320, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request c3928f7e-11e1-4723-86d3-1bedcb4432a4, 2026-11-20T21:03:02.57 to 2026-11-20T21:14:52.637, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v22-dax-calc-columns on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 2,443 MB vs 1,841 MB (+602 MB), Power Query 1,789 MB vs 1,707 MB, model 1,030 MB vs 778 MB.
- Model size in memory when the full refresh started: 98 MB. The refresh may use the SKU maximum minus this: 25,502 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,968 MB: fits (82%); F16 5,022 MB: fits (49%); F32 10,142 MB: fits (24%); F64 25,502 MB: fits (10%); PPU 102,302 MB: fits (2%); F2-csv 2,968 MB: fits (82%); F2-sql 2,968 MB: fits (82%); F64-NE 25,502 MB: fits (10%); F64-NE-csv 25,502 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  683e80a5-7d57-493c-a708-3a0b8ce5350c TabularSequencePoint        685.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        606.9   203.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        600.1   203.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        596.7   203.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        139.9   161.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        137.4   137.1        0
                                Sales.Sales Line Label       TabularRefresh         54.1    53.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.5    26.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         46.2    26.9        0
                                   Sales.Customer Name       TabularRefresh         42.1    36.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         41.2    26.3  1679846
                         Sales.Customer Lifetime Sales       TabularRefresh         22.5    17.3        0
```

## Log

```
2026-11-20T21:02:25Z run 20261120T210147Z-v22-330a: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T21:02:40Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T21:02:42Z F64: v22-dax-calc-columns is 683e80a5-7d57-493c-a708-3a0b8ce5350c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T21:03:02Z F64: model size in memory before the refresh: 97.8 MB
2026-11-20T21:03:02Z F64: refresh started, request c3928f7e-11e1-4723-86d3-1bedcb4432a4
2026-11-20T21:15:20Z F64: refresh refreshed (Completed) 
2026-11-20T21:15:20Z F64: monitoring database Monitoring KQL database
2026-11-20T21:15:38Z F64: ExecutionMetrics event found
2026-11-20T21:17:50Z F64: model size in memory right after the refresh: 1030.5 MB
```
