# Harness run 20261121T140323Z-v35-330a

- Task: refresh
- Variant: v35-calc-tables-four-copies
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 55897210-1d5b-4d91-8aac-fec5e1920a7e
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 13,139 MB, Power Query 1,783 MB, duration 10 min, CPU 1,054 s, rows 147,082,700, model 2,816 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 902655f0-82e4-4b04-9df1-dc1beb04e062, 2026-11-21T14:06:35.047 to 2026-11-21T14:17:46.13, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v35-calc-tables-four-copies on F64 data-10m-v1: refreshed, peak 13,063 MB (2026-11-21T07:49:54Z).
  - Peak change: +76 MB (+0.6%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 13,139 MB vs 1,649 MB (+11,490 MB), Power Query 1,783 MB vs 1,417 MB, model 2,816 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,815 MB. The refresh may use the SKU maximum minus this: 22,785 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 251 MB: OVER (5239%); F16 2,305 MB: OVER (570%); F32 7,425 MB: OVER (177%); F64 22,785 MB: fits (58%); PPU 99,585 MB: fits (13%); F2-csv 251 MB: OVER (5239%); F2-sql 251 MB: OVER (5239%); F64-NE 22,785 MB: fits (58%); F64-NE-csv 22,785 MB: fits (58%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec     Rows
            d4c8e929-5a3c-4171-a267-8dc68a857e76 TabularSequencePoint        619.4     0.8        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        353.2   110.5        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        347.7   110.4        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        346.3   110.4 23719935
                           Sales Copy.Sales Copy       TabularRefresh        253.8   231.6        0
                           Sales Copy.Sales Copy              Process        220.1   216.0        0
                           Sales Copy.Sales Copy             ReadData        216.2   215.9 94879740
                     Sales Summary.Sales Summary       TabularRefresh         56.9    37.9        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         53.8    62.4        0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         52.7    52.7        0
                           Sales Copy.Sales Copy    AnalyzeEncodeData         43.3    85.6        0
                           Sales Copy.Sales Copy             VertiPaq         38.2    38.2        0
```

## Log

```
2026-11-21T14:05:52Z run 20261121T140323Z-v35-330a: variant=v35-calc-tables-four-copies data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T14:06:04Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T14:06:06Z F64: v35-calc-tables-four-copies is d4c8e929-5a3c-4171-a267-8dc68a857e76, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T14:06:34Z F64: model size in memory before the refresh: 2815.2 MB
2026-11-21T14:06:35Z F64: refresh started, request 902655f0-82e4-4b04-9df1-dc1beb04e062
2026-11-21T14:17:47Z F64: refresh refreshed (Completed) 
2026-11-21T14:17:47Z F64: monitoring database Monitoring KQL database
2026-11-21T14:19:22Z F64: ExecutionMetrics event found
2026-11-21T14:21:32Z F64: model size in memory right after the refresh: 2816.2 MB
```
