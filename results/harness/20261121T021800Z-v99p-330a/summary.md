# Harness run 20261121T021800Z-v99p-330a

- Task: refresh
- Variant: v99p-high-cardinality
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 63649b94-73b2-4bd4-8b3b-287a6aee6759
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,901 MB, Power Query 1,839 MB, duration 13 min, CPU 1,334 s, rows 215,521,995, model 2,472 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request de023136-6a2b-4de4-942c-851d5c3089d2, 2026-11-21T02:21:40.22 to 2026-11-21T02:35:13.917, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99p-high-cardinality on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 2,901 MB vs 1,841 MB (+1,060 MB), Power Query 1,839 MB vs 1,707 MB, model 2,472 MB vs 778 MB.
- Model size in memory when the full refresh started: 174 MB. The refresh may use the SKU maximum minus this: 25,426 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,892 MB: OVER (100%); F16 4,946 MB: fits (59%); F32 10,066 MB: fits (29%); F64 25,426 MB: fits (11%); PPU 102,226 MB: fits (3%); F2-csv 2,892 MB: OVER (100%); F2-sql 2,892 MB: OVER (100%); F64-NE 25,426 MB: fits (11%); F64-NE-csv 25,426 MB: fits (11%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  5369ab57-f76f-43d8-9a2b-7448b05f00d8 TabularSequencePoint        775.9     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        700.8   244.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        693.4   244.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        691.3   243.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         93.8   114.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         91.2    90.8        0
                                Sales.Sales Line Label       TabularRefresh         52.5    52.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         44.5    24.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         41.6    24.5        0
                                   Sales.Customer Name       TabularRefresh         39.1    34.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.6    24.0  1679846
                         Sales.Customer Lifetime Sales       TabularRefresh         20.2    15.4        0
```

## Log

```
2026-11-21T02:20:47Z run 20261121T021800Z-v99p-330a: variant=v99p-high-cardinality data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T02:21:00Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T02:21:04Z F64: v99p-high-cardinality is 5369ab57-f76f-43d8-9a2b-7448b05f00d8, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T02:21:40Z F64: model size in memory before the refresh: 174.2 MB
2026-11-21T02:21:40Z F64: refresh started, request de023136-6a2b-4de4-942c-851d5c3089d2
2026-11-21T02:35:22Z F64: refresh refreshed (Completed) 
2026-11-21T02:35:22Z F64: monitoring database Monitoring KQL database
2026-11-21T02:35:42Z F64: ExecutionMetrics event found
2026-11-21T02:37:52Z F64: model size in memory right after the refresh: 2471.7 MB
```
