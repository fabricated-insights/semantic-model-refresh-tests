# Harness run 20261122T060022Z-v23-c057

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: cc4a310c-4dcc-4ae2-a8f6-1dc39eda7dfc
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 13,064 MB, Power Query 1,841 MB, duration 25 min, CPU 2,236 s, rows 75,922,895, model 1,391 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 66a13e26-b1f8-49bc-845e-90169fb172e8, 2026-11-22T06:09:03.373 to 2026-11-22T06:34:43.77, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64-NE-api data-10m-v1: refreshed, peak 13,139 MB (2026-11-22T02:42:11Z).
  - Peak change: -75 MB (-0.6%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T03:34:53Z): peak 13,064 MB vs 1,092 MB (+11,972 MB), Power Query 1,841 MB vs 992 MB, model 1,391 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,397 MB. The refresh may use the SKU maximum minus this: 24,203 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,669 MB: OVER (783%); F16 3,723 MB: OVER (351%); F32 8,843 MB: OVER (148%); F64 24,203 MB: fits (54%); PPU 101,003 MB: fits (13%); F2-csv 1,669 MB: OVER (783%); F2-sql 1,669 MB: OVER (783%); F64-NE 24,203 MB: fits (54%); F64-NE-csv 24,203 MB: fits (54%); F64-NE-api 24,203 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  be2a95ef-8bdc-4ba6-b841-ba3586d60351 TabularSequencePoint       1495.0     2.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1313.4   205.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1312.1   205.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1308.8   205.0 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        163.5   130.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        140.7   152.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        139.0   137.8        0
                                 Sales Copy.Sales Copy              Process        108.6   106.0        0
                                 Sales Copy.Sales Copy             ReadData        106.2   106.0 23719935
                           Sales Summary.Sales Summary       TabularRefresh         95.1    61.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         75.5    27.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         74.2    27.1        0
```

## Log

```
2026-11-22T06:03:01Z run 20261122T060022Z-v23-c057: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T06:03:05Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T06:07:01Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (16 files)
2026-11-22T06:08:32Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T06:08:32Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T06:09:03Z F64-NE-api: model size in memory before the refresh: 1396.6 MB
2026-11-22T06:09:03Z F64-NE-api: refresh started, request 66a13e26-b1f8-49bc-845e-90169fb172e8
2026-11-22T06:34:47Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T06:34:47Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T06:36:23Z F64-NE-api: ExecutionMetrics event found
2026-11-22T06:38:34Z F64-NE-api: model size in memory right after the refresh: 1391.2 MB
```
