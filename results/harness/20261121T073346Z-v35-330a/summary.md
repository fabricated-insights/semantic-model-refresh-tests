# Harness run 20261121T073346Z-v35-330a

- Task: refresh
- Variant: v35-calc-tables-four-copies
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a09ff7ca-77ec-4e27-a906-aeb7b3468c07
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 13,063 MB, Power Query 1,784 MB, duration 10 min, CPU 1,027 s, rows 147,082,700, model 2,815 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 2280bfe2-4b40-461d-b7ed-6c859d80866c, 2026-11-21T07:34:57.783 to 2026-11-21T07:45:54.83, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v35-calc-tables-four-copies on F64 data-10m-v1: refreshed, peak 13,062 MB (2026-11-21T00:53:29Z).
  - Peak change: +1 MB (+0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 13,063 MB vs 1,842 MB (+11,221 MB), Power Query 1,784 MB vs 1,706 MB, model 2,815 MB vs 700 MB.
- Model size in memory when the full refresh started: 2,807 MB. The refresh may use the SKU maximum minus this: 22,793 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 259 MB: OVER (5048%); F16 2,313 MB: OVER (565%); F32 7,433 MB: OVER (176%); F64 22,793 MB: fits (57%); PPU 99,593 MB: fits (13%); F2-csv 259 MB: OVER (5048%); F2-sql 259 MB: OVER (5048%); F64-NE 22,793 MB: fits (57%); F64-NE-csv 22,793 MB: fits (57%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec     Rows
            d4c8e929-5a3c-4171-a267-8dc68a857e76 TabularSequencePoint        603.6     0.9        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        351.2   107.9        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        345.0   107.9        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        344.1   107.9 23719935
                           Sales Copy.Sales Copy       TabularRefresh        240.3   223.1        0
                           Sales Copy.Sales Copy              Process        213.5   209.9        0
                           Sales Copy.Sales Copy             ReadData        210.2   209.8 94879740
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         56.0    64.8        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         54.9    54.8        0
                     Sales Summary.Sales Summary       TabularRefresh         49.7    32.8        0
                           Sales Copy.Sales Copy    AnalyzeEncodeData         43.4    86.4        0
                           Sales Copy.Sales Copy             VertiPaq         38.4    38.3        0
```

## Log

```
2026-11-21T07:34:24Z run 20261121T073346Z-v35-330a: variant=v35-calc-tables-four-copies data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T07:34:37Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T07:34:39Z F64: v35-calc-tables-four-copies is d4c8e929-5a3c-4171-a267-8dc68a857e76, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T07:34:57Z F64: model size in memory before the refresh: 2807.2 MB
2026-11-21T07:34:57Z F64: refresh started, request 2280bfe2-4b40-461d-b7ed-6c859d80866c
2026-11-21T07:46:09Z F64: refresh refreshed (Completed) 
2026-11-21T07:46:10Z F64: monitoring database Monitoring KQL database
2026-11-21T07:47:45Z F64: ExecutionMetrics event found
2026-11-21T07:49:56Z F64: model size in memory right after the refresh: 2815.2 MB
```
