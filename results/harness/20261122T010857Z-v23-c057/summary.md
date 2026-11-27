# Harness run 20261122T010857Z-v23-c057

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 978b19d0-e12c-4bf6-9f0e-762b346861b2
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 13,063 MB, Power Query 226 MB, duration 26 min, CPU 2,398 s, rows 75,922,895, model 1,380 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request a956e06a-04fe-4245-b262-044504e3e3f0, 2026-11-22T01:15:28.74 to 2026-11-22T01:42:25.203, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64-NE-api data-10m-v1: refreshed, peak 13,071 MB (2026-11-21T19:29:15Z).
  - Peak change: -8 MB (-0.1%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T22:48:17Z): peak 13,063 MB vs 1,090 MB (+11,973 MB), Power Query 226 MB vs 573 MB, model 1,380 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,397 MB. The refresh may use the SKU maximum minus this: 24,203 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,669 MB: OVER (783%); F16 3,723 MB: OVER (351%); F32 8,843 MB: OVER (148%); F64 24,203 MB: fits (54%); PPU 101,003 MB: fits (13%); F2-csv 1,669 MB: OVER (783%); F2-sql 1,669 MB: OVER (783%); F64-NE 24,203 MB: fits (54%); F64-NE-csv 24,203 MB: fits (54%); F64-NE-api 24,203 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  be2a95ef-8bdc-4ba6-b841-ba3586d60351 TabularSequencePoint       1571.7     2.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1386.0   214.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1380.7   214.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1377.1   214.4 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        167.9   131.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        150.5   163.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        148.6   148.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh        112.6    38.2        0
                                 Sales Copy.Sales Copy              Process        109.5   106.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process        106.8    38.0        0
                                 Sales Copy.Sales Copy             ReadData        106.5   106.3 23719935
                           Sales Summary.Sales Summary       TabularRefresh        102.5    66.9        0
```

## Log

```
2026-11-22T01:09:34Z run 20261122T010857Z-v23-c057: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T01:09:38Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T01:13:34Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (16 files)
2026-11-22T01:15:05Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T01:15:05Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T01:15:28Z F64-NE-api: model size in memory before the refresh: 1397.0 MB
2026-11-22T01:15:28Z F64-NE-api: refresh started, request a956e06a-04fe-4245-b262-044504e3e3f0
2026-11-22T01:42:43Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T01:42:43Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T01:44:18Z F64-NE-api: ExecutionMetrics event found
2026-11-22T01:46:28Z F64-NE-api: model size in memory right after the refresh: 1380.3 MB
```
