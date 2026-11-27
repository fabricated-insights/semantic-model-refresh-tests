# Harness run 20261121T023815Z-v00-330a

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 1f01a81d-5bbe-444b-9d5f-c12dc3b39425
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,842 MB, Power Query 1,706 MB, duration 10 min, CPU 1,019 s, rows 25,506,840, model 700 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 288b4f6e-696f-4219-ab81-ca99b2f654b2, 2026-11-21T02:41:27.17 to 2026-11-21T02:51:37.77, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64 data-10m-v1: refreshed, peak 1,841 MB (2026-11-20T20:11:20Z).
  - Peak change: +1 MB (+0.1%).
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (78%); F16 4,420 MB: fits (42%); F32 9,540 MB: fits (19%); F64 24,900 MB: fits (7%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (78%); F2-sql 2,366 MB: fits (78%); F64-NE 24,900 MB: fits (7%); F64-NE-csv 24,900 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  aee1f825-0998-43ef-9b7c-fa80d819f127 TabularSequencePoint        588.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        580.9   190.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        572.6   190.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        569.8   189.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        133.2   145.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        131.3   131.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.0    27.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.0    27.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.9    26.6  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.2    17.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.2     0.0        0
                                         Customer.Name       TabularRefresh          7.2     0.0        0
```

## Log

```
2026-11-21T02:40:39Z run 20261121T023815Z-v00-330a: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T02:40:52Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T02:40:54Z F64: v00-baseline is aee1f825-0998-43ef-9b7c-fa80d819f127, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T02:41:27Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T02:41:27Z F64: refresh started, request 288b4f6e-696f-4219-ab81-ca99b2f654b2
2026-11-21T02:51:39Z F64: refresh refreshed (Completed) 
2026-11-21T02:51:39Z F64: monitoring database Monitoring KQL database
2026-11-21T02:53:14Z F64: ExecutionMetrics event found
2026-11-21T02:55:24Z F64: model size in memory right after the refresh: 700.0 MB
```
