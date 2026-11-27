# Harness run 20261121T003636Z-v35-330a

- Task: refresh
- Variant: v35-calc-tables-four-copies
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 7c1c9c25-b015-487b-8e09-6d1c0b36998c
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 13,062 MB, Power Query 1,586 MB, duration 10 min, CPU 1,029 s, rows 147,082,700, model 2,807 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request b9786afb-b8b9-4cd6-bb14-582c398c0db6, 2026-11-21T00:39:19.593 to 2026-11-21T00:50:12.263, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v35-calc-tables-four-copies on F64 data-10m-v1: refreshed, peak 13,141 MB (2026-11-20T13:55:38Z).
  - Peak change: -79 MB (-0.6%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 13,062 MB vs 1,841 MB (+11,221 MB), Power Query 1,586 MB vs 1,707 MB, model 2,807 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,814 MB. The refresh may use the SKU maximum minus this: 22,786 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 252 MB: OVER (5187%); F16 2,306 MB: OVER (566%); F32 7,426 MB: OVER (176%); F64 22,786 MB: fits (57%); PPU 99,586 MB: fits (13%); F2-csv 252 MB: OVER (5187%); F2-sql 252 MB: OVER (5187%); F64-NE 22,786 MB: fits (57%); F64-NE-csv 22,786 MB: fits (57%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec     Rows
            d4c8e929-5a3c-4171-a267-8dc68a857e76 TabularSequencePoint        599.2     0.9        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        347.0   111.0        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        343.5   111.0        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        342.5   111.0 23719935
                           Sales Copy.Sales Copy       TabularRefresh        239.8   222.7        0
                           Sales Copy.Sales Copy              Process        212.8   209.4        0
                           Sales Copy.Sales Copy             ReadData        209.5   209.3 94879740
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         54.4    63.3        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         53.2    53.2        0
                     Sales Summary.Sales Summary       TabularRefresh         49.8    33.0        0
                           Sales Copy.Sales Copy    AnalyzeEncodeData         43.3    85.1        0
                           Sales Copy.Sales Copy             VertiPaq         38.2    38.3        0
```

## Log

```
2026-11-21T00:38:38Z run 20261121T003636Z-v35-330a: variant=v35-calc-tables-four-copies data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T00:38:53Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T00:38:55Z F64: v35-calc-tables-four-copies is d4c8e929-5a3c-4171-a267-8dc68a857e76, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:39:19Z F64: model size in memory before the refresh: 2814.2 MB
2026-11-21T00:39:19Z F64: refresh started, request b9786afb-b8b9-4cd6-bb14-582c398c0db6
2026-11-21T00:50:31Z F64: refresh refreshed (Completed) 
2026-11-21T00:50:31Z F64: monitoring database Monitoring KQL database
2026-11-21T00:51:20Z F64: ExecutionMetrics event found
2026-11-21T00:53:31Z F64: model size in memory right after the refresh: 2807.2 MB
```
