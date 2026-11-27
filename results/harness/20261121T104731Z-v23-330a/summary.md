# Harness run 20261121T104731Z-v23-330a

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 914143ba-be70-405d-84e0-c09f90392fd1
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 13,140 MB, Power Query 1,801 MB, duration 8 min, CPU 902 s, rows 75,922,895, model 1,381 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 446456f7-4782-4da4-903a-f89dc6e64a63, 2026-11-21T10:48:36.69 to 2026-11-21T10:57:25.607, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64 data-10m-v1: refreshed, peak 13,061 MB (2026-11-21T04:14:12Z).
  - Peak change: +79 MB (+0.6%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 13,140 MB vs 1,649 MB (+11,491 MB), Power Query 1,801 MB vs 1,417 MB, model 1,381 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,380 MB. The refresh may use the SKU maximum minus this: 24,220 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,686 MB: OVER (779%); F16 3,740 MB: OVER (351%); F32 8,860 MB: OVER (148%); F64 24,220 MB: fits (54%); PPU 101,020 MB: fits (13%); F2-csv 1,686 MB: OVER (779%); F2-sql 1,686 MB: OVER (779%); F64-NE 24,220 MB: fits (54%); F64-NE-csv 24,220 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  247f4e17-b0ab-46b0-9657-92e852883e58 TabularSequencePoint        498.0     0.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        401.2   116.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        397.2   116.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        396.0   116.9 23719935
                                 Sales Copy.Sales Copy       TabularRefresh         88.0    69.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         70.6    79.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         69.2    69.1        0
                                 Sales Copy.Sales Copy              Process         58.6    55.9        0
                                 Sales Copy.Sales Copy             ReadData         55.9    55.8 23719935
                           Sales Summary.Sales Summary       TabularRefresh         52.8    34.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         44.7    20.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.2    20.8        0
```

## Log

```
2026-11-21T10:48:05Z run 20261121T104731Z-v23-330a: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T10:48:18Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T10:48:19Z F64: v23-dax-calc-tables is 247f4e17-b0ab-46b0-9657-92e852883e58, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T10:48:36Z F64: model size in memory before the refresh: 1379.6 MB
2026-11-21T10:48:36Z F64: refresh started, request 446456f7-4782-4da4-903a-f89dc6e64a63
2026-11-21T10:57:48Z F64: refresh refreshed (Completed) 
2026-11-21T10:57:48Z F64: monitoring database Monitoring KQL database
2026-11-21T10:58:38Z F64: ExecutionMetrics event found
2026-11-21T11:00:49Z F64: model size in memory right after the refresh: 1381.0 MB
```
