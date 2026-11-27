# Harness run 20261122T000855Z-v18-c057

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 8f1c9e08-6943-47ad-9b40-3572c3a6b7ef
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 4,020 MB, Power Query 3,996 MB, duration 20 min, CPU 2,005 s, rows 25,507,430, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 64289ead-2f56-4da1-92b2-a49f72807cbb, 2026-11-22T00:13:45.06 to 2026-11-22T00:33:36.72, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64-NE-api data-10m-v1: refreshed, peak 1,952 MB (2026-11-21T18:56:12Z).
  - Peak change: +2,068 MB (+105.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T22:48:17Z): peak 4,020 MB vs 1,090 MB (+2,930 MB), Power Query 3,996 MB vs 573 MB, model 778 MB vs 783 MB.
- Model size in memory when the full refresh started: 705 MB. The refresh may use the SKU maximum minus this: 24,895 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,361 MB: OVER (170%); F16 4,415 MB: fits (91%); F32 9,535 MB: fits (42%); F64 24,895 MB: fits (16%); PPU 101,695 MB: fits (4%); F2-csv 2,361 MB: OVER (170%); F2-sql 2,361 MB: OVER (170%); F64-NE 24,895 MB: fits (16%); F64-NE-csv 24,895 MB: fits (16%); F64-NE-api 24,895 MB: fits (16%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  37127252-994e-449c-81a8-0167affba946 TabularSequencePoint       1174.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1167.1   184.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1165.4   184.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1162.1   184.1 23719935
                 Store Year Summary.Store Year Summary       TabularRefresh        364.2     0.1        0
                 Store Year Summary.Store Year Summary           ExecuteSql        363.8     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        143.3   155.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        141.6   141.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         69.9    25.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         68.2    25.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         64.1    24.7  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.6    16.7        0
```

## Log

```
2026-11-22T00:11:12Z run 20261122T000855Z-v18-c057: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T00:11:15Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T00:11:50Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (13 files)
2026-11-22T00:13:21Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T00:13:21Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T00:13:44Z F64-NE-api: model size in memory before the refresh: 704.6 MB
2026-11-22T00:13:45Z F64-NE-api: refresh started, request 64289ead-2f56-4da1-92b2-a49f72807cbb
2026-11-22T00:33:58Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T00:33:58Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T00:35:34Z F64-NE-api: ExecutionMetrics event found
2026-11-22T00:35:37Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
