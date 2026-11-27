# Harness run 20261121T145935Z-v99n-330a

- Task: refresh
- Variant: v99n-text-staging
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: d2487131-169f-4c0e-8d0a-2de8f21f1d8c
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,951 MB, Power Query 1,838 MB, duration 47 min, CPU 3,162 s, rows 215,500,442, model 972 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 09e5ce87-a762-411d-91bb-dae43ba11db1, 2026-11-21T15:00:40.293 to 2026-11-21T15:47:35.933, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99n-text-staging on F64 data-10m-v1: refreshed, peak 1,734 MB (2026-11-21T09:16:36Z).
  - Peak change: +217 MB (+12.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 1,951 MB vs 1,649 MB (+302 MB), Power Query 1,838 MB vs 1,417 MB, model 972 MB vs 778 MB.
- Model size in memory when the full refresh started: 876 MB. The refresh may use the SKU maximum minus this: 24,724 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,190 MB: fits (89%); F16 4,244 MB: fits (46%); F32 9,364 MB: fits (21%); F64 24,724 MB: fits (8%); PPU 101,524 MB: fits (2%); F2-csv 2,190 MB: fits (89%); F2-sql 2,190 MB: fits (89%); F64-NE 24,724 MB: fits (8%); F64-NE-csv 24,724 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  08ef8a12-823e-4975-bebb-3bc315fc0c5d TabularSequencePoint       2796.3     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       2760.6   182.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       2757.1   182.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       2756.3   182.8 23719935
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         38.2    13.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         36.4    13.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         34.7    13.1  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         27.8    42.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         26.1    26.1        0
                                Sales.Sales Line Label       TabularRefresh         22.2    22.3        0
                                   Sales.Customer Name       TabularRefresh         20.0    17.2        0
                         Sales.Customer Lifetime Sales       TabularRefresh         11.7     9.3        0
```

## Log

```
2026-11-21T14:59:59Z run 20261121T145935Z-v99n-330a: variant=v99n-text-staging data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T15:00:12Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T15:00:22Z F64: v99n-text-staging is 08ef8a12-823e-4975-bebb-3bc315fc0c5d, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T15:00:40Z F64: model size in memory before the refresh: 875.7 MB
2026-11-21T15:00:40Z F64: refresh started, request 09e5ce87-a762-411d-91bb-dae43ba11db1
2026-11-21T15:47:57Z F64: refresh refreshed (Completed) 
2026-11-21T15:47:57Z F64: monitoring database Monitoring KQL database
2026-11-21T15:48:46Z F64: ExecutionMetrics event found
2026-11-21T15:50:57Z F64: model size in memory right after the refresh: 971.6 MB
```
