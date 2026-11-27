# Harness run 20261121T070306Z-v33-330a

- Task: refresh
- Variant: v33-auto-date-time
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 29843bdc-1d30-4ebe-85d8-1f619acceb1f
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,951 MB, Power Query 1,749 MB, duration 6 min, CPU 606 s, rows 25,736,944, model 779 MB (Backup step in SemanticModelLogs)
- Refresh request 1e643eb6-9223-4b3e-9268-548c62fa34cf, 2026-11-21T07:06:03.43 to 2026-11-21T07:12:34.647, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v33-auto-date-time on F64 data-10m-v1: refreshed, peak 1,998 MB (2026-11-21T00:19:21Z).
  - Peak change: -47 MB (-2.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 1,951 MB vs 1,842 MB (+109 MB), Power Query 1,749 MB vs 1,706 MB, model 779 MB vs 700 MB.
- Model size in memory when the full refresh started: 703 MB. The refresh may use the SKU maximum minus this: 24,897 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,363 MB: fits (83%); F16 4,417 MB: fits (44%); F32 9,537 MB: fits (20%); F64 24,897 MB: fits (8%); PPU 101,697 MB: fits (2%); F2-csv 2,363 MB: fits (83%); F2-sql 2,363 MB: fits (83%); F64-NE 24,897 MB: fits (8%); F64-NE-csv 24,897 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  79c2f30d-ee15-45f7-92a8-73654d03e1a1 TabularSequencePoint        376.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        372.5   109.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        368.4   109.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        367.2   109.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         60.7    69.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         59.5    59.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         28.2    13.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         26.7    13.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         24.7    13.0  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          5.8    11.2        0
                                         Customer.Name       TabularRefresh          4.1     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          3.9     0.0        0
```

## Log

```
2026-11-21T07:05:24Z run 20261121T070306Z-v33-330a: variant=v33-auto-date-time data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T07:05:37Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T07:05:39Z F64: v33-auto-date-time is 79c2f30d-ee15-45f7-92a8-73654d03e1a1, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T07:06:03Z F64: model size in memory before the refresh: 702.7 MB
2026-11-21T07:06:03Z F64: refresh started, request 1e643eb6-9223-4b3e-9268-548c62fa34cf
2026-11-21T07:12:44Z F64: refresh refreshed (Completed) 
2026-11-21T07:12:44Z F64: monitoring database Monitoring KQL database
2026-11-21T07:14:20Z F64: ExecutionMetrics event found
2026-11-21T07:14:38Z F64: model size in memory right after the refresh: 702.7 MB
```
