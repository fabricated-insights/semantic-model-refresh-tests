# Harness run 20261121T091720Z-v99p-330a

- Task: refresh
- Variant: v99p-high-cardinality
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 04c872e0-074a-41a6-a7d5-755f560acc97
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,902 MB, Power Query 1,194 MB, duration 12 min, CPU 1,293 s, rows 215,521,995, model 2,472 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 184387a9-2d0b-4b9c-9248-809a6e797a93, 2026-11-21T09:20:28.9 to 2026-11-21T09:33:28.597, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99p-high-cardinality on F64 data-10m-v1: refreshed, peak 2,901 MB (2026-11-21T02:37:50Z).
  - Peak change: +1 MB (+0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,902 MB vs 1,842 MB (+1,060 MB), Power Query 1,194 MB vs 1,706 MB, model 2,472 MB vs 700 MB.
- Model size in memory when the full refresh started: 2,472 MB. The refresh may use the SKU maximum minus this: 23,128 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 594 MB: OVER (488%); F16 2,648 MB: OVER (110%); F32 7,768 MB: fits (37%); F64 23,128 MB: fits (13%); PPU 99,928 MB: fits (3%); F2-csv 594 MB: OVER (488%); F2-sql 594 MB: OVER (488%); F64-NE 23,128 MB: fits (13%); F64-NE-csv 23,128 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  5369ab57-f76f-43d8-9a2b-7448b05f00d8 TabularSequencePoint        740.1     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        669.4   236.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        660.9   236.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        658.9   236.0 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         85.7   106.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         83.2    83.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         50.7    26.7        0
                                Sales.Sales Line Label       TabularRefresh         50.1    49.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         46.7    26.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         42.8    26.2  1679846
                                   Sales.Customer Name       TabularRefresh         37.5    32.6        0
                         Sales.Customer Lifetime Sales       TabularRefresh         18.3    13.7        0
```

## Log

```
2026-11-21T09:19:49Z run 20261121T091720Z-v99p-330a: variant=v99p-high-cardinality data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T09:19:59Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T09:20:01Z F64: v99p-high-cardinality is 5369ab57-f76f-43d8-9a2b-7448b05f00d8, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T09:20:28Z F64: model size in memory before the refresh: 2471.7 MB
2026-11-21T09:20:29Z F64: refresh started, request 184387a9-2d0b-4b9c-9248-809a6e797a93
2026-11-21T09:33:41Z F64: refresh refreshed (Completed) 
2026-11-21T09:33:41Z F64: monitoring database Monitoring KQL database
2026-11-21T09:34:30Z F64: ExecutionMetrics event found
2026-11-21T09:36:41Z F64: model size in memory right after the refresh: 2471.7 MB
```
