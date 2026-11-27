# Harness run 20261122T214944Z-v23-4475

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: cbefd408-af5d-424f-81f1-5dfdae6fe5a0
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 13,065 MB, Power Query 289 MB, duration 24 min, CPU 2,137 s, rows 75,922,895, model 1,384 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 5284b84a-2d5d-4331-8f43-3762214e4f32, 2026-11-22T21:55:52.533 to 2026-11-22T22:20:34.32, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v23-dax-calc-tables on F64-NE-api data-10m-v1: refreshed, peak 13,145 MB (2026-11-22T07:33:21Z).
  - Peak change: -80 MB (-0.6%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 13,065 MB vs 1,659 MB (+11,406 MB), Power Query 289 MB vs 1,477 MB, model 1,384 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,388 MB. The refresh may use the SKU maximum minus this: 24,212 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,678 MB: OVER (779%); F16 3,732 MB: OVER (350%); F32 8,852 MB: OVER (148%); F64 24,212 MB: fits (54%); PPU 101,012 MB: fits (13%); F2-csv 1,678 MB: OVER (779%); F2-sql 1,678 MB: OVER (779%); F64-NE 24,212 MB: fits (54%); F64-NE-csv 24,212 MB: fits (54%); F64-NE-api 24,212 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  be2a95ef-8bdc-4ba6-b841-ba3586d60351 TabularSequencePoint       1439.6     2.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1268.8   197.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1264.9   197.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1262.2   197.3 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        154.2   121.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        127.9   140.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        126.2   126.0        0
                                 Sales Copy.Sales Copy              Process        101.3    98.2        0
                                 Sales Copy.Sales Copy             ReadData         98.2    98.1 23719935
                           Sales Summary.Sales Summary       TabularRefresh         91.5    58.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         74.3    26.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         69.9    26.7        0
```

## Log

```
2026-11-22T21:50:18Z run 20261122T214944Z-v23-4475: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T21:50:20Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T21:53:57Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (16 files)
2026-11-22T21:55:28Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T21:55:28Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T21:55:52Z F64-NE-api: model size in memory before the refresh: 1387.9 MB
2026-11-22T21:55:53Z F64-NE-api: refresh started, request 5284b84a-2d5d-4331-8f43-3762214e4f32
2026-11-22T22:20:37Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T22:20:37Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T22:22:13Z F64-NE-api: ExecutionMetrics event found
2026-11-22T22:24:23Z F64-NE-api: model size in memory right after the refresh: 1383.7 MB
```
