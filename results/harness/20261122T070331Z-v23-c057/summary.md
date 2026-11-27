# Harness run 20261122T070331Z-v23-c057

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 78639531-29c7-4a24-af01-3a33c9ab47c0
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 13,145 MB, Power Query 1,757 MB, duration 17 min, CPU 1,755 s, rows 75,922,895, model 1,388 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 8f2a875b-175a-4743-9318-012c041664a9, 2026-11-22T07:12:05.977 to 2026-11-22T07:29:53.043, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64-NE-api data-10m-v1: refreshed, peak 13,062 MB (2026-11-22T07:02:55Z).
  - Peak change: +83 MB (+0.6%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T03:34:53Z): peak 13,145 MB vs 1,092 MB (+12,053 MB), Power Query 1,757 MB vs 992 MB, model 1,388 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,380 MB. The refresh may use the SKU maximum minus this: 24,220 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,686 MB: OVER (780%); F16 3,740 MB: OVER (352%); F32 8,860 MB: OVER (148%); F64 24,220 MB: fits (54%); PPU 101,020 MB: fits (13%); F2-csv 1,686 MB: OVER (780%); F2-sql 1,686 MB: OVER (780%); F64-NE 24,220 MB: fits (54%); F64-NE-csv 24,220 MB: fits (54%); F64-NE-api 24,220 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  be2a95ef-8bdc-4ba6-b841-ba3586d60351 TabularSequencePoint       1022.7     2.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        843.1   210.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        837.0   210.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        833.9   210.0 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        161.7   127.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        139.1   152.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        137.2   137.0        0
                                 Sales Copy.Sales Copy              Process        105.1   102.6        0
                                 Sales Copy.Sales Copy             ReadData        102.6   102.5 23719935
                           Sales Summary.Sales Summary       TabularRefresh         97.0    62.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         80.0    32.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         74.3    32.5        0
```

## Log

```
2026-11-22T07:05:47Z run 20261122T070331Z-v23-c057: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T07:05:50Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T07:10:06Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (16 files)
2026-11-22T07:11:38Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType sql
2026-11-22T07:11:38Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-22T07:12:05Z F64-NE-api: model size in memory before the refresh: 1380.5 MB
2026-11-22T07:12:06Z F64-NE-api: refresh started, request 8f2a875b-175a-4743-9318-012c041664a9
2026-11-22T07:30:19Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T07:30:19Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T07:31:12Z F64-NE-api: ExecutionMetrics event found
2026-11-22T07:33:23Z F64-NE-api: model size in memory right after the refresh: 1388.4 MB
```
