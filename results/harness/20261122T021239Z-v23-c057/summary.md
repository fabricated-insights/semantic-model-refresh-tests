# Harness run 20261122T021239Z-v23-c057

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 314da05c-4929-4f27-9504-a3926b7de63c
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 13,139 MB, Power Query 573 MB, duration 17 min, CPU 1,741 s, rows 75,922,895, model 1,391 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request c9c3295f-ffee-4ec4-b175-6c0ceddfdd45, 2026-11-22T02:20:44.967 to 2026-11-22T02:38:18.28, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64-NE-api data-10m-v1: refreshed, peak 13,062 MB (2026-11-22T02:12:09Z).
  - Peak change: +77 MB (+0.6%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T22:48:17Z): peak 13,139 MB vs 1,090 MB (+12,049 MB), Power Query 573 MB vs 573 MB, model 1,391 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,381 MB. The refresh may use the SKU maximum minus this: 24,219 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,685 MB: OVER (780%); F16 3,739 MB: OVER (351%); F32 8,859 MB: OVER (148%); F64 24,219 MB: fits (54%); PPU 101,019 MB: fits (13%); F2-csv 1,685 MB: OVER (780%); F2-sql 1,685 MB: OVER (780%); F64-NE 24,219 MB: fits (54%); F64-NE-csv 24,219 MB: fits (54%); F64-NE-api 24,219 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  be2a95ef-8bdc-4ba6-b841-ba3586d60351 TabularSequencePoint       1009.9     2.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        817.7   209.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        808.7   209.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        805.6   209.8 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        173.4   134.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        141.9   155.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        139.9   139.8        0
                                 Sales Copy.Sales Copy              Process        112.6   109.2        0
                                 Sales Copy.Sales Copy             ReadData        109.3   109.1 23719935
                           Sales Summary.Sales Summary       TabularRefresh        105.7    68.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         64.9    27.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         55.9    27.2        0
```

## Log

```
2026-11-22T02:14:46Z run 20261122T021239Z-v23-c057: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T02:14:49Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T02:18:45Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (16 files)
2026-11-22T02:20:16Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType sql
2026-11-22T02:20:17Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-22T02:20:44Z F64-NE-api: model size in memory before the refresh: 1381.2 MB
2026-11-22T02:20:45Z F64-NE-api: refresh started, request c9c3295f-ffee-4ec4-b175-6c0ceddfdd45
2026-11-22T02:38:28Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T02:38:28Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T02:40:03Z F64-NE-api: ExecutionMetrics event found
2026-11-22T02:42:13Z F64-NE-api: model size in memory right after the refresh: 1390.8 MB
```
