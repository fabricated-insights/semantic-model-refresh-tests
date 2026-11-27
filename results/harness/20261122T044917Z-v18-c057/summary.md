# Harness run 20261122T044917Z-v18-c057

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: cbcd3fa0-cbf4-4f5f-98a6-b41c851a9e91
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,085 MB, Power Query 430 MB, duration 24 min, CPU 2,293 s, rows 25,507,430, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request ffedc06c-27ad-4f7f-a6d2-a59204ee0457, 2026-11-22T04:54:05.91 to 2026-11-22T05:18:08.183, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64-NE-api data-10m-v1: refreshed, peak 1,095 MB (2026-11-22T01:08:23Z).
  - Peak change: -10 MB (-0.9%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T03:34:53Z): peak 1,085 MB vs 1,092 MB (-7 MB), Power Query 430 MB vs 992 MB, model 778 MB vs 783 MB.
- Model size in memory when the full refresh started: 710 MB. The refresh may use the SKU maximum minus this: 24,890 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,356 MB: fits (46%); F16 4,410 MB: fits (25%); F32 9,530 MB: fits (11%); F64 24,890 MB: fits (4%); PPU 101,690 MB: fits (1%); F2-csv 2,356 MB: fits (46%); F2-sql 2,356 MB: fits (46%); F64-NE 24,890 MB: fits (4%); F64-NE-csv 24,890 MB: fits (4%); F64-NE-api 24,890 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  37127252-994e-449c-81a8-0167affba946 TabularSequencePoint       1420.5     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1413.0   191.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1409.7   191.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1406.1   191.2 23719935
                 Store Year Summary.Store Year Summary       TabularRefresh        397.1     0.1        0
                 Store Year Summary.Store Year Summary           ExecuteSql        396.7     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        150.8   163.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        148.9   148.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         77.5    25.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         75.2    25.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         70.7    24.6  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.3    17.4        0
```

## Log

```
2026-11-22T04:51:31Z run 20261122T044917Z-v18-c057: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T04:51:33Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T04:52:09Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (13 files)
2026-11-22T04:53:40Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T04:53:40Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T04:54:05Z F64-NE-api: model size in memory before the refresh: 709.9 MB
2026-11-22T04:54:06Z F64-NE-api: refresh started, request ffedc06c-27ad-4f7f-a6d2-a59204ee0457
2026-11-22T05:18:20Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T05:18:20Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T05:19:10Z F64-NE-api: ExecutionMetrics event found
2026-11-22T05:20:17Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
