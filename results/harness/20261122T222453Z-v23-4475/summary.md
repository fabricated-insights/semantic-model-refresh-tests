# Harness run 20261122T222453Z-v23-4475

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 38a7db52-353e-4a6f-9628-d946f4ac25d6
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 13,063 MB, Power Query 1,457 MB, duration 14 min, CPU 1,501 s, rows 75,922,895, model 1,384 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 36033000-6739-4073-a841-c8565ad019ea, 2026-11-22T22:32:58.497 to 2026-11-22T22:47:12.023, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64-NE-api data-10m-v1: refreshed, peak 13,065 MB (2026-11-22T22:24:21Z).
  - Peak change: -2 MB (-0.0%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 13,063 MB vs 1,659 MB (+11,404 MB), Power Query 1,457 MB vs 1,477 MB, model 1,384 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,380 MB. The refresh may use the SKU maximum minus this: 24,220 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,686 MB: OVER (775%); F16 3,740 MB: OVER (349%); F32 8,860 MB: OVER (147%); F64 24,220 MB: fits (54%); PPU 101,020 MB: fits (13%); F2-csv 1,686 MB: OVER (775%); F2-sql 1,686 MB: OVER (775%); F64-NE 24,220 MB: fits (54%); F64-NE-csv 24,220 MB: fits (54%); F64-NE-api 24,220 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  be2a95ef-8bdc-4ba6-b841-ba3586d60351 TabularSequencePoint        813.1     2.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        637.0   201.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        625.9   201.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        623.7   201.0 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        159.6   126.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        133.0   145.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        131.0   130.8        0
                                 Sales Copy.Sales Copy              Process        104.7   102.3        0
                                 Sales Copy.Sales Copy             ReadData        102.5   102.3 23719935
                           Sales Summary.Sales Summary       TabularRefresh         94.5    61.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.9    27.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.6    26.9        0
```

## Log

```
2026-11-22T22:27:20Z run 20261122T222453Z-v23-4475: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T22:27:22Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T22:30:58Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (16 files)
2026-11-22T22:32:29Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T22:32:30Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T22:32:58Z F64-NE-api: model size in memory before the refresh: 1380.5 MB
2026-11-22T22:32:58Z F64-NE-api: refresh started, request 36033000-6739-4073-a841-c8565ad019ea
2026-11-22T22:47:40Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T22:47:41Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T22:47:59Z F64-NE-api: ExecutionMetrics event found
2026-11-22T22:50:09Z F64-NE-api: model size in memory right after the refresh: 1384.2 MB
```
