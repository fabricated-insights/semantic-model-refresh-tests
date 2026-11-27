# Harness run 20261122T030444Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 2440a680-c1f4-421b-95b1-d18829857159
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,842 MB, Power Query 1,663 MB, duration 8 min, CPU 829 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 8089a2f4-2721-4cdd-8d30-e82aa88785b1, 2026-11-22T03:08:08.633 to 2026-11-22T03:16:07.53, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-10m-v1: refreshed, peak 1,085 MB (2026-11-22T03:04:04Z).
  - Peak change: +757 MB (+69.8%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (78%); F16 4,420 MB: fits (42%); F32 9,540 MB: fits (19%); F64 24,900 MB: fits (7%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (78%); F2-sql 2,366 MB: fits (78%); F64-NE 24,900 MB: fits (7%); F64-NE-csv 24,900 MB: fits (7%); F64-NE-api 24,900 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        462.3     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        456.2   148.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        448.9   148.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        446.2   148.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        125.1   135.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        123.7   123.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         39.4    20.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         36.1    20.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         32.8    20.0  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          7.4    14.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          6.7     0.0        0
                                         Customer.Name       TabularRefresh          5.7     0.0        0
```

## Log

```
2026-11-22T03:05:23Z run 20261122T030444Z-v00-c057: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T03:05:25Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T03:05:59Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (12 files)
2026-11-22T03:07:31Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T03:07:31Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T03:08:08Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-22T03:08:08Z F64-NE-api: refresh started, request 8089a2f4-2721-4cdd-8d30-e82aa88785b1
2026-11-22T03:16:20Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T03:16:20Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T03:17:55Z F64-NE-api: ExecutionMetrics event found
2026-11-22T03:17:58Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
