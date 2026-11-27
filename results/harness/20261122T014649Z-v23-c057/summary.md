# Harness run 20261122T014649Z-v23-c057

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: d6cce9c8-2506-4ebe-b53d-d05fa4dd5897
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 13,062 MB, Power Query 1,410 MB, duration 13 min, CPU 1,489 s, rows 75,922,895, model 1,378 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 2304d2c5-6349-47d8-9542-5f8f1e0a00f5, 2026-11-22T01:55:29.463 to 2026-11-22T02:09:10.047, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64-NE-api data-10m-v1: refreshed, peak 13,063 MB (2026-11-22T01:46:26Z).
  - Peak change: -1 MB (-0.0%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T22:48:17Z): peak 13,062 MB vs 1,090 MB (+11,972 MB), Power Query 1,410 MB vs 573 MB, model 1,378 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,379 MB. The refresh may use the SKU maximum minus this: 24,221 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,687 MB: OVER (774%); F16 3,741 MB: OVER (349%); F32 8,861 MB: OVER (147%); F64 24,221 MB: fits (54%); PPU 101,021 MB: fits (13%); F2-csv 1,687 MB: OVER (774%); F2-sql 1,687 MB: OVER (774%); F64-NE 24,221 MB: fits (54%); F64-NE-csv 24,221 MB: fits (54%); F64-NE-api 24,221 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  be2a95ef-8bdc-4ba6-b841-ba3586d60351 TabularSequencePoint        775.6     2.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        592.1   195.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        579.8   195.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        577.1   195.7 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        166.1   131.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        142.7   156.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        140.9   140.7        0
                                 Sales Copy.Sales Copy              Process        109.7   106.9        0
                                 Sales Copy.Sales Copy             ReadData        106.9   106.8 23719935
                           Sales Summary.Sales Summary       TabularRefresh         96.9    62.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         51.6    28.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.8    28.6        0
```

## Log

```
2026-11-22T01:49:29Z run 20261122T014649Z-v23-c057: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T01:49:31Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T01:53:27Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (16 files)
2026-11-22T01:54:58Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T01:54:58Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T01:55:29Z F64-NE-api: model size in memory before the refresh: 1378.8 MB
2026-11-22T01:55:29Z F64-NE-api: refresh started, request 2304d2c5-6349-47d8-9542-5f8f1e0a00f5
2026-11-22T02:09:11Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T02:09:11Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T02:10:01Z F64-NE-api: ExecutionMetrics event found
2026-11-22T02:12:12Z F64-NE-api: model size in memory right after the refresh: 1378.5 MB
```
