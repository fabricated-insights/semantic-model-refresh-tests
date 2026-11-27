# Harness run 20261121T041502Z-v24-330a

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: ec1b03a4-3847-4d15-9b3a-79cdb357d666
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,454 MB, Power Query 1,868 MB, duration 10 min, CPU 1,058 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request b371a55f-ed52-413a-a6fc-78977dd199ae, 2026-11-21T04:16:17.283 to 2026-11-21T04:26:17.82, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24-bidirectional on F64 data-10m-v1: refreshed, peak 1,787 MB (2026-11-20T21:47:39Z).
  - Peak change: +667 MB (+37.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,454 MB vs 1,842 MB (+612 MB), Power Query 1,868 MB vs 1,706 MB, model 778 MB vs 700 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: OVER (104%); F16 4,420 MB: fits (56%); F32 9,540 MB: fits (26%); F64 24,900 MB: fits (10%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: OVER (104%); F2-sql 2,366 MB: OVER (104%); F64-NE 24,900 MB: fits (10%); F64-NE-csv 24,900 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint        581.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        574.3   198.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        568.9   198.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        565.0   198.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        167.8   181.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        165.8   165.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.5    26.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.2    26.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.4    26.2  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.3    17.8        0
                                         Customer.Name       TabularRefresh          6.9     0.0        0
                                    Sales.Order Number       TabularRefresh          6.6     0.0        0
```

## Log

```
2026-11-21T04:15:43Z run 20261121T041502Z-v24-330a: variant=v24-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T04:15:58Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T04:16:00Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T04:16:17Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T04:16:17Z F64: refresh started, request b371a55f-ed52-413a-a6fc-78977dd199ae
2026-11-21T04:26:29Z F64: refresh refreshed (Completed) 
2026-11-21T04:26:29Z F64: monitoring database Monitoring KQL database
2026-11-21T04:28:05Z F64: ExecutionMetrics event found
2026-11-21T04:28:07Z F64: model size in memory right after the refresh: 700.0 MB
```
