# Harness run 20261121T093706Z-v00-330a

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: f713cef4-bcc7-42b7-9534-2de695386dc1
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,649 MB, Power Query 1,417 MB, duration 9 min, CPU 981 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 857c7ddb-9fad-4d5d-a0a0-1211cc430979, 2026-11-21T09:39:58.097 to 2026-11-21T09:49:43.167, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64 data-10m-v1: refreshed, peak 1,842 MB (2026-11-21T02:55:22Z).
  - Peak change: -193 MB (-10.5%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (70%); F16 4,420 MB: fits (37%); F32 9,540 MB: fits (17%); F64 24,900 MB: fits (7%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (70%); F2-sql 2,366 MB: fits (70%); F64-NE 24,900 MB: fits (7%); F64-NE-csv 24,900 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  aee1f825-0998-43ef-9b7c-fa80d819f127 TabularSequencePoint        565.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        557.8   186.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        550.3   186.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        547.2   186.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        127.5   139.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        125.9   125.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.8    26.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.2    26.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.5    25.9  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.6    16.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          7.3     0.0        0
                                    Sales.Order Number       TabularRefresh          6.9     0.0        0
```

## Log

```
2026-11-21T09:39:19Z run 20261121T093706Z-v00-330a: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T09:39:30Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T09:39:32Z F64: v00-baseline is aee1f825-0998-43ef-9b7c-fa80d819f127, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T09:39:58Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T09:39:58Z F64: refresh started, request 857c7ddb-9fad-4d5d-a0a0-1211cc430979
2026-11-21T09:50:09Z F64: refresh refreshed (Completed) 
2026-11-21T09:50:10Z F64: monitoring database Monitoring KQL database
2026-11-21T09:50:59Z F64: ExecutionMetrics event found
2026-11-21T09:51:02Z F64: model size in memory right after the refresh: 700.0 MB
```
