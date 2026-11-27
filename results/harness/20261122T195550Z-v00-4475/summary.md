# Harness run 20261122T195550Z-v00-4475

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 84c3a169-88a4-42c8-84c4-6125043cb9a5
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,659 MB, Power Query 1,477 MB, duration 9 min, CPU 976 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request f4b15a40-c817-4379-86e2-def56231b813, 2026-11-22T19:58:57.56 to 2026-11-22T20:08:30.717, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-10m-v1: refreshed, peak 1,085 MB (2026-11-22T19:55:14Z).
  - Peak change: +574 MB (+52.9%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (70%); F16 4,420 MB: fits (38%); F32 9,540 MB: fits (17%); F64 24,900 MB: fits (7%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (70%); F2-sql 2,366 MB: fits (70%); F64-NE 24,900 MB: fits (7%); F64-NE-csv 24,900 MB: fits (7%); F64-NE-api 24,900 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        554.5     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        547.7   180.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        536.0   180.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        533.4   180.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        137.3   149.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        135.6   135.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.7    23.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         39.7    23.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         36.0    23.2  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         11.2     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.1    18.0        0
                                         Customer.Name       TabularRefresh          7.0     0.0        0
```

## Log

```
2026-11-22T19:56:29Z run 20261122T195550Z-v00-4475: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T19:56:32Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T19:57:07Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (12 files)
2026-11-22T19:58:38Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T19:58:38Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T19:58:57Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-22T19:58:57Z F64-NE-api: refresh started, request f4b15a40-c817-4379-86e2-def56231b813
2026-11-22T20:08:39Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T20:08:39Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T20:10:15Z F64-NE-api: ExecutionMetrics event found
2026-11-22T20:10:17Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
