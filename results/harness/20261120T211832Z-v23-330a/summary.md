# Harness run 20261120T211832Z-v23-330a

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: e4428f0c-26e1-4bed-8e26-53a1e3dc61df
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 13,062 MB, Power Query 1,326 MB, duration 7 min, CPU 791 s, rows 75,922,895, model 1,379 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 6259930a-49c3-4cc5-99c7-c58ae97c1215, 2026-11-20T21:22:10.163 to 2026-11-20T21:29:44.793, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64 data-10m-v1: refreshed, peak 13,062 MB (2026-11-12T12:27:42Z).
  - Peak change: +0 MB (+0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 13,062 MB vs 1,841 MB (+11,221 MB), Power Query 1,326 MB vs 1,707 MB, model 1,379 MB vs 778 MB.
- Model size in memory when the full refresh started: 149 MB. The refresh may use the SKU maximum minus this: 25,451 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,917 MB: OVER (448%); F16 4,971 MB: OVER (263%); F32 10,091 MB: OVER (129%); F64 25,451 MB: fits (51%); PPU 102,251 MB: fits (13%); F2-csv 2,917 MB: OVER (448%); F2-sql 2,917 MB: OVER (448%); F64-NE 25,451 MB: fits (51%); F64-NE-csv 25,451 MB: fits (51%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  247f4e17-b0ab-46b0-9657-92e852883e58 TabularSequencePoint        427.5     0.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        336.3   110.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        333.1   110.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        332.2   110.4 23719935
                                 Sales Copy.Sales Copy       TabularRefresh         82.9    66.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         57.4    66.1        0
                                 Sales Copy.Sales Copy              Process         56.5    53.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         56.2    56.2        0
                                 Sales Copy.Sales Copy             ReadData         53.8    53.8 23719935
                           Sales Summary.Sales Summary       TabularRefresh         49.4    33.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         25.0    13.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         23.4    13.5        0
```

## Log

```
2026-11-20T21:21:20Z run 20261120T211832Z-v23-330a: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T21:21:36Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T21:21:44Z F64: v23-dax-calc-tables is 247f4e17-b0ab-46b0-9657-92e852883e58, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T21:22:10Z F64: model size in memory before the refresh: 148.6 MB
2026-11-20T21:22:10Z F64: refresh started, request 6259930a-49c3-4cc5-99c7-c58ae97c1215
2026-11-20T21:29:52Z F64: refresh refreshed (Completed) 
2026-11-20T21:29:52Z F64: monitoring database Monitoring KQL database
2026-11-20T21:30:42Z F64: ExecutionMetrics event found
2026-11-20T21:32:54Z F64: model size in memory right after the refresh: 1379.2 MB
```
