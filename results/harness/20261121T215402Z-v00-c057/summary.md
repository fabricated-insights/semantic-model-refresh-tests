# Harness run 20261121T215402Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 66acb3c7-8294-4201-a807-7c21243d1800
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,085 MB, Power Query 200 MB, duration 16 min, CPU 1,378 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 58af181c-49d7-403e-861f-8023e0b5a2e3, 2026-11-21T21:57:07.267 to 2026-11-21T22:13:46.273, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-10m-v1: refreshed, peak 1,092 MB (2026-11-21T17:50:16Z).
  - Peak change: -7 MB (-0.6%).
- Model size in memory when the full refresh started: 705 MB. The refresh may use the SKU maximum minus this: 24,895 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,361 MB: fits (46%); F16 4,415 MB: fits (25%); F32 9,535 MB: fits (11%); F64 24,895 MB: fits (4%); PPU 101,695 MB: fits (1%); F2-csv 2,361 MB: fits (46%); F2-sql 2,361 MB: fits (46%); F64-NE 24,895 MB: fits (4%); F64-NE-csv 24,895 MB: fits (4%); F64-NE-api 24,895 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        982.3     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        976.5   150.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        973.1   150.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        970.1   150.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        128.9   139.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        127.5   127.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         55.2    20.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.5    20.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         47.8    19.6  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          7.6    14.2        0
                                    Sales.Order Number       TabularRefresh          5.5     0.0        0
                                         Customer.Name       TabularRefresh          5.2     0.0        0
```

## Log

```
2026-11-21T21:54:35Z run 20261121T215402Z-v00-c057: variant=v00-baseline data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T21:54:37Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T21:54:56Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (12 files)
2026-11-21T21:56:28Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType csv
2026-11-21T21:56:28Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T21:57:07Z F64-NE-api: model size in memory before the refresh: 705.4 MB
2026-11-21T21:57:07Z F64-NE-api: refresh started, request 58af181c-49d7-403e-861f-8023e0b5a2e3
2026-11-21T22:13:50Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T22:13:50Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T22:14:39Z F64-NE-api: ExecutionMetrics event found
2026-11-21T22:16:02Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
