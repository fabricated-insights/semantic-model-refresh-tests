# Harness run 20261121T012441Z-v99n-330a

- Task: refresh
- Variant: v99n-text-staging
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 19193016-8e44-49f6-8dc1-c3327a06016d
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,727 MB, Power Query 1,544 MB, duration 46 min, CPU 3,089 s, rows 215,500,442, model 972 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 596fa8a0-7e28-4d32-a2d2-cdcad0928f56, 2026-11-21T01:27:25.827 to 2026-11-21T02:13:33.587, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99n-text-staging on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 1,727 MB vs 1,841 MB (-114 MB), Power Query 1,544 MB vs 1,707 MB, model 972 MB vs 778 MB.
- Model size in memory when the full refresh started: 91 MB. The refresh may use the SKU maximum minus this: 25,509 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,975 MB: fits (58%); F16 5,029 MB: fits (34%); F32 10,149 MB: fits (17%); F64 25,509 MB: fits (7%); PPU 102,309 MB: fits (2%); F2-csv 2,975 MB: fits (58%); F2-sql 2,975 MB: fits (58%); F64-NE 25,509 MB: fits (7%); F64-NE-csv 25,509 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  08ef8a12-823e-4975-bebb-3bc315fc0c5d TabularSequencePoint       2746.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       2709.2   164.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       2703.2   164.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       2702.5   164.8 23719935
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         39.3    13.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         36.6    13.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         34.7    13.5  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         28.8    42.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         27.3    27.3        0
                                Sales.Sales Line Label       TabularRefresh         22.9    22.8        0
                                   Sales.Customer Name       TabularRefresh         20.8    17.8        0
                         Sales.Customer Lifetime Sales       TabularRefresh         11.6     9.2        0
```

## Log

```
2026-11-21T01:26:46Z run 20261121T012441Z-v99n-330a: variant=v99n-text-staging data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T01:26:58Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T01:27:01Z F64: v99n-text-staging is 08ef8a12-823e-4975-bebb-3bc315fc0c5d, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:27:25Z F64: model size in memory before the refresh: 90.7 MB
2026-11-21T01:27:25Z F64: refresh started, request 596fa8a0-7e28-4d32-a2d2-cdcad0928f56
2026-11-21T02:13:43Z F64: refresh refreshed (Completed) 
2026-11-21T02:13:43Z F64: monitoring database Monitoring KQL database
2026-11-21T02:15:19Z F64: ExecutionMetrics event found
2026-11-21T02:17:29Z F64: model size in memory right after the refresh: 971.6 MB
```
