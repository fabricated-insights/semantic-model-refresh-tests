# Harness run 20261121T005420Z-v36-330a

- Task: refresh
- Variant: v36-calc-summary-month-grain
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 9a012481-bae9-44ef-91f6-669e51c14532
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 14,685 MB, Power Query 1,322 MB, duration 7 min, CPU 796 s, rows 78,870,826, model 1,407 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 83c51a29-afee-42e6-9327-477005c373f6, 2026-11-21T00:55:13.073 to 2026-11-21T01:02:53.14, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v36-calc-summary-month-grain on F64 data-10m-v1: refreshed, peak 14,683 MB (2026-11-20T14:11:04Z).
  - Peak change: +2 MB (+0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 14,685 MB vs 1,841 MB (+12,844 MB), Power Query 1,322 MB vs 1,707 MB, model 1,407 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,405 MB. The refresh may use the SKU maximum minus this: 24,195 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,661 MB: OVER (884%); F16 3,715 MB: OVER (395%); F32 8,835 MB: OVER (166%); F64 24,195 MB: fits (61%); PPU 100,995 MB: fits (15%); F2-csv 1,661 MB: OVER (884%); F2-sql 1,661 MB: OVER (884%); F64-NE 24,195 MB: fits (61%); F64-NE-csv 24,195 MB: fits (61%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  9ab77bda-e29b-4924-9f6e-10b460e7f7c4 TabularSequencePoint        431.2     0.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        335.1   108.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        331.3   108.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        330.2   107.9 23719935
                                 Sales Copy.Sales Copy       TabularRefresh         87.5    66.7        0
                                 Sales Copy.Sales Copy              Process         60.9    53.8        0
                           Sales Summary.Sales Summary       TabularRefresh         59.7    40.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         55.2    64.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         54.1    54.0        0
                                 Sales Copy.Sales Copy             ReadData         53.9    53.8 23719935
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         24.9    13.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         23.1    13.3        0
```

## Log

```
2026-11-21T00:54:43Z run 20261121T005420Z-v36-330a: variant=v36-calc-summary-month-grain data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T00:54:56Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T00:54:58Z F64: v36-calc-summary-month-grain is 9ab77bda-e29b-4924-9f6e-10b460e7f7c4, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:55:12Z F64: model size in memory before the refresh: 1404.6 MB
2026-11-21T00:55:13Z F64: refresh started, request 83c51a29-afee-42e6-9327-477005c373f6
2026-11-21T01:02:54Z F64: refresh refreshed (Completed) 
2026-11-21T01:02:54Z F64: monitoring database Monitoring KQL database
2026-11-21T01:03:43Z F64: ExecutionMetrics event found
2026-11-21T01:05:54Z F64: model size in memory right after the refresh: 1407.2 MB
```
