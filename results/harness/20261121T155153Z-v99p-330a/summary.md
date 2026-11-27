# Harness run 20261121T155153Z-v99p-330a

- Task: refresh
- Variant: v99p-high-cardinality
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: e085f46c-eaee-4ac3-8d5b-47a611bbee8c
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,855 MB, Power Query 1,191 MB, duration 12 min, CPU 1,242 s, rows 215,521,995, model 2,472 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 859507c7-20de-45de-9e15-157976cdcfa1, 2026-11-21T15:52:51.367 to 2026-11-21T16:05:23.45, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99p-high-cardinality on F64 data-10m-v1: refreshed, peak 2,902 MB (2026-11-21T09:36:39Z).
  - Peak change: -47 MB (-1.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 2,855 MB vs 1,649 MB (+1,206 MB), Power Query 1,191 MB vs 1,417 MB, model 2,472 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,472 MB. The refresh may use the SKU maximum minus this: 23,128 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 594 MB: OVER (480%); F16 2,648 MB: OVER (108%); F32 7,768 MB: fits (37%); F64 23,128 MB: fits (12%); PPU 99,928 MB: fits (3%); F2-csv 594 MB: OVER (480%); F2-sql 594 MB: OVER (480%); F64-NE 23,128 MB: fits (12%); F64-NE-csv 23,128 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  5369ab57-f76f-43d8-9a2b-7448b05f00d8 TabularSequencePoint        709.6     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        627.9   227.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        619.6   227.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        617.6   227.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         82.6   103.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         80.1    79.9        0
                                Sales.Sales Line Label       TabularRefresh         56.5    56.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         43.2    24.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         39.2    24.7        0
                                   Sales.Customer Name       TabularRefresh         39.1    33.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         36.0    24.2  1679846
                         Sales.Customer Lifetime Sales       TabularRefresh         20.7    16.0        0
```

## Log

```
2026-11-21T15:52:18Z run 20261121T155153Z-v99p-330a: variant=v99p-high-cardinality data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T15:52:32Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T15:52:34Z F64: v99p-high-cardinality is 5369ab57-f76f-43d8-9a2b-7448b05f00d8, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T15:52:51Z F64: model size in memory before the refresh: 2471.7 MB
2026-11-21T15:52:51Z F64: refresh started, request 859507c7-20de-45de-9e15-157976cdcfa1
2026-11-21T16:05:33Z F64: refresh refreshed (Completed) 
2026-11-21T16:05:33Z F64: monitoring database Monitoring KQL database
2026-11-21T16:07:09Z F64: ExecutionMetrics event found
2026-11-21T16:09:19Z F64: model size in memory right after the refresh: 2471.7 MB
```
