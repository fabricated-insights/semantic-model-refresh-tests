# Harness run 20261121T051519Z-v26-330a

- Task: refresh
- Variant: v26-bad-dax
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 89c58a8d-c37d-4c2c-8720-077827d7f102
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,296 MB, Power Query 1,831 MB, duration 11 min, CPU 1,104 s, rows 25,506,840, model 700 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 29a27fbf-cd6f-4cd9-9a7c-4cdcd5b2936d, 2026-11-21T05:18:43.853 to 2026-11-21T05:29:36.143, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v26-bad-dax on F64 data-10m-v1: refreshed, peak 1,849 MB (2026-11-20T22:42:18Z).
  - Peak change: +447 MB (+24.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,296 MB vs 1,842 MB (+454 MB), Power Query 1,831 MB vs 1,706 MB, model 700 MB vs 700 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (97%); F16 4,420 MB: fits (52%); F32 9,540 MB: fits (24%); F64 24,900 MB: fits (9%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (97%); F2-sql 2,366 MB: fits (97%); F64-NE 24,900 MB: fits (9%); F64-NE-csv 24,900 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  59ff6c07-aebe-46b6-b8b5-9ad2216819f2 TabularSequencePoint        630.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        622.3   211.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        615.3   211.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        612.0   211.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        149.5   162.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        147.6   147.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         52.4    30.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         48.9    30.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         44.4    30.3  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.2    17.8        0
                                    Sales.Order Number       TabularRefresh          7.8     0.0        0
                                         Customer.Name       TabularRefresh          7.7     0.0        0
```

## Log

```
2026-11-21T05:18:04Z run 20261121T051519Z-v26-330a: variant=v26-bad-dax data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T05:18:16Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T05:18:18Z F64: v26-bad-dax is 59ff6c07-aebe-46b6-b8b5-9ad2216819f2, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T05:18:43Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T05:18:44Z F64: refresh started, request 29a27fbf-cd6f-4cd9-9a7c-4cdcd5b2936d
2026-11-21T05:29:56Z F64: refresh refreshed (Completed) 
2026-11-21T05:29:56Z F64: monitoring database Monitoring KQL database
2026-11-21T05:31:33Z F64: ExecutionMetrics event found
2026-11-21T05:33:43Z F64: model size in memory right after the refresh: 700.0 MB
```
