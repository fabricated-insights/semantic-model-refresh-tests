# Harness run 20261121T110118Z-v24-330a

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b61fce35-3240-4a00-95a9-04c9cf8113f7
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,652 MB, Power Query 1,408 MB, duration 11 min, CPU 1,142 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 6ea8ccea-cba7-48f5-82be-cefed3998eba, 2026-11-21T11:02:28.607 to 2026-11-21T11:13:24.07, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24-bidirectional on F64 data-10m-v1: refreshed, peak 2,454 MB (2026-11-21T04:28:06Z).
  - Peak change: -802 MB (-32.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 1,652 MB vs 1,649 MB (+3 MB), Power Query 1,408 MB vs 1,417 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (70%); F16 4,420 MB: fits (37%); F32 9,540 MB: fits (17%); F64 24,900 MB: fits (7%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (70%); F2-sql 2,366 MB: fits (70%); F64-NE 24,900 MB: fits (7%); F64-NE-csv 24,900 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint        635.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        628.0   207.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        621.1   207.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        616.7   207.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        176.6   190.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        174.5   174.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         55.1    28.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.9    27.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         46.4    27.4  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.4    18.7        0
                                         Customer.Name       TabularRefresh          8.6     0.0        0
                                    Sales.Order Number       TabularRefresh          7.2     0.0        0
```

## Log

```
2026-11-21T11:01:57Z run 20261121T110118Z-v24-330a: variant=v24-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T11:02:08Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T11:02:10Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T11:02:28Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T11:02:28Z F64: refresh started, request 6ea8ccea-cba7-48f5-82be-cefed3998eba
2026-11-21T11:13:40Z F64: refresh refreshed (Completed) 
2026-11-21T11:13:40Z F64: monitoring database Monitoring KQL database
2026-11-21T11:15:16Z F64: ExecutionMetrics event found
2026-11-21T11:15:19Z F64: model size in memory right after the refresh: 700.0 MB
```
