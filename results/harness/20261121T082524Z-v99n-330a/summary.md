# Harness run 20261121T082524Z-v99n-330a

- Task: refresh
- Variant: v99n-text-staging
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 8cf68ad3-1822-4eae-a538-a141cc6144e3
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,734 MB, Power Query 1,336 MB, duration 46 min, CPU 3,104 s, rows 215,500,442, model 972 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 0ba73b0d-1bd3-430b-86c2-e3438a75bc1c, 2026-11-21T08:26:32.67 to 2026-11-21T09:12:43.537, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99n-text-staging on F64 data-10m-v1: refreshed, peak 1,727 MB (2026-11-21T02:17:27Z).
  - Peak change: +7 MB (+0.4%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 1,734 MB vs 1,842 MB (-108 MB), Power Query 1,336 MB vs 1,706 MB, model 972 MB vs 700 MB.
- Model size in memory when the full refresh started: 972 MB. The refresh may use the SKU maximum minus this: 24,628 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,094 MB: fits (83%); F16 4,148 MB: fits (42%); F32 9,268 MB: fits (19%); F64 24,628 MB: fits (7%); PPU 101,428 MB: fits (2%); F2-csv 2,094 MB: fits (83%); F2-sql 2,094 MB: fits (83%); F64-NE 24,628 MB: fits (7%); F64-NE-csv 24,628 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  08ef8a12-823e-4975-bebb-3bc315fc0c5d TabularSequencePoint       2754.6     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       2717.4   164.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       2714.0   164.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       2713.2   164.3 23719935
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         39.6    14.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         37.8    14.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         35.9    13.8  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         29.7    43.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         28.2    28.2        0
                                Sales.Sales Line Label       TabularRefresh         22.8    22.8        0
                                   Sales.Customer Name       TabularRefresh         20.5    17.7        0
                         Sales.Customer Lifetime Sales       TabularRefresh         12.3     9.9        0
```

## Log

```
2026-11-21T08:26:03Z run 20261121T082524Z-v99n-330a: variant=v99n-text-staging data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T08:26:14Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T08:26:16Z F64: v99n-text-staging is 08ef8a12-823e-4975-bebb-3bc315fc0c5d, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T08:26:32Z F64: model size in memory before the refresh: 971.6 MB
2026-11-21T08:26:32Z F64: refresh started, request 0ba73b0d-1bd3-430b-86c2-e3438a75bc1c
2026-11-21T09:12:50Z F64: refresh refreshed (Completed) 
2026-11-21T09:12:50Z F64: monitoring database Monitoring KQL database
2026-11-21T09:14:26Z F64: ExecutionMetrics event found
2026-11-21T09:16:38Z F64: model size in memory right after the refresh: 971.6 MB
```
