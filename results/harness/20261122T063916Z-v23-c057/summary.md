# Harness run 20261122T063916Z-v23-c057

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 3d9cb0f8-7c6a-46f2-b598-ed38e40f07a9
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 13,062 MB, Power Query 1,933 MB, duration 13 min, CPU 1,506 s, rows 75,922,895, model 1,380 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 3580f0d5-de41-4c9b-89a9-85a24a6d9fc5, 2026-11-22T06:45:44.957 to 2026-11-22T06:59:38.557, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64-NE-api data-10m-v1: refreshed, peak 13,064 MB (2026-11-22T06:38:32Z).
  - Peak change: -2 MB (-0.0%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T03:34:53Z): peak 13,062 MB vs 1,092 MB (+11,970 MB), Power Query 1,933 MB vs 992 MB, model 1,380 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,382 MB. The refresh may use the SKU maximum minus this: 24,218 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,684 MB: OVER (776%); F16 3,738 MB: OVER (349%); F32 8,858 MB: OVER (147%); F64 24,218 MB: fits (54%); PPU 101,018 MB: fits (13%); F2-csv 1,684 MB: OVER (776%); F2-sql 1,684 MB: OVER (776%); F64-NE 24,218 MB: fits (54%); F64-NE-csv 24,218 MB: fits (54%); F64-NE-api 24,218 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  be2a95ef-8bdc-4ba6-b841-ba3586d60351 TabularSequencePoint        791.1     2.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        615.4   196.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        604.9   196.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        602.4   196.1 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        158.6   124.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        136.3   149.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        134.4   134.2        0
                                 Sales Copy.Sales Copy              Process        103.4   100.5        0
                                 Sales Copy.Sales Copy             ReadData        100.7   100.5 23719935
                           Sales Summary.Sales Summary       TabularRefresh         93.8    59.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         63.7    30.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         59.6    30.5        0
```

## Log

```
2026-11-22T06:39:50Z run 20261122T063916Z-v23-c057: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T06:39:53Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T06:43:49Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (16 files)
2026-11-22T06:45:20Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T06:45:20Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T06:45:44Z F64-NE-api: model size in memory before the refresh: 1382.5 MB
2026-11-22T06:45:45Z F64-NE-api: refresh started, request 3580f0d5-de41-4c9b-89a9-85a24a6d9fc5
2026-11-22T06:59:57Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T06:59:57Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T07:00:47Z F64-NE-api: ExecutionMetrics event found
2026-11-22T07:02:57Z F64-NE-api: model size in memory right after the refresh: 1380.5 MB
```
