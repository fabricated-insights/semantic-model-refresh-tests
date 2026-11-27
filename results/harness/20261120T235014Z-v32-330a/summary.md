# Harness run 20261120T235014Z-v32-330a

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: eed81491-a026-4354-a3ab-69f0468163ef
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 4,502 MB, Power Query 1,320 MB, duration 11 min, CPU 1,357 s, rows 252,452,475, model 3,071 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request d99e3c2f-bb59-4cac-a578-da3d0208e5ef, 2026-11-20T23:51:50.81 to 2026-11-21T00:03:57.34, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v32-calc-columns-aggregate on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 4,502 MB vs 1,841 MB (+2,661 MB), Power Query 1,320 MB vs 1,707 MB, model 3,071 MB vs 778 MB.
- Model size in memory when the full refresh started: 341 MB. The refresh may use the SKU maximum minus this: 25,259 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,725 MB: OVER (165%); F16 4,779 MB: fits (94%); F32 9,899 MB: fits (45%); F64 25,259 MB: fits (18%); PPU 102,059 MB: fits (4%); F2-csv 2,725 MB: OVER (165%); F2-sql 2,725 MB: OVER (165%); F64-NE 25,259 MB: fits (18%); F64-NE-csv 25,259 MB: fits (18%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint        684.7     0.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        602.0   213.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        594.6   213.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        591.6   213.0 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        112.2   133.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        109.8   109.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         50.5    26.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.0    26.3        0
                          Sales.Line Share Of Customer       TabularRefresh         42.3    22.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.7    25.9  1679846
                                     Sales.Order Total       TabularRefresh         31.7    19.2        0
                             Sales.Line Share Of Order       TabularRefresh         31.2    16.0        0
```

## Log

```
2026-11-20T23:50:59Z run 20261120T235014Z-v32-330a: variant=v32-calc-columns-aggregate data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T23:51:13Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T23:51:33Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:51:50Z F64: model size in memory before the refresh: 341.3 MB
2026-11-20T23:51:51Z F64: refresh started, request d99e3c2f-bb59-4cac-a578-da3d0208e5ef
2026-11-21T00:04:03Z F64: refresh refreshed (Completed) 
2026-11-21T00:04:03Z F64: monitoring database Monitoring KQL database
2026-11-21T00:05:40Z F64: ExecutionMetrics event found
2026-11-21T00:07:50Z F64: model size in memory right after the refresh: 3070.6 MB
```
