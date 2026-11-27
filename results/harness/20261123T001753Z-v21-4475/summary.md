# Harness run 20261123T001753Z-v21-4475

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: a1bef28a-2bde-4b51-9748-5d99eb84ed59
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 25,451 MB, Power Query 24,503 MB, duration 29 min, CPU 3,540 s, rows 25,506,840, model n/a (no size)
- Refresh request 9f6b8855-3c21-4a77-be4c-15282fd1786d, 2026-11-23T00:20:39.667 to 2026-11-23T00:50:03.88, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-api data-10m-v1: failed, peak 25,441 MB (2026-11-23T00:17:08Z).
  - Peak change: +10 MB (+0.0%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 25,451 MB vs 1,659 MB (+23,792 MB), Power Query 24,503 MB vs 1,477 MB, model n/a vs 778 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (856%); F16 5,028 MB: OVER (506%); F32 10,148 MB: OVER (251%); F64 25,508 MB: fits (100%); PPU 102,308 MB: fits (25%); F2-csv 2,974 MB: OVER (856%); F2-sql 2,974 MB: OVER (856%); F64-NE 25,508 MB: fits (100%); F64-NE-csv 25,508 MB: fits (100%); F64-NE-api 25,508 MB: fits (100%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25485 MB, memory limit 25481 MB, database size before command execution 118 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                    Object      OperationDetailName                        Began Ended EndStatus
      43d9dae7-d39b-401d-83c8-505ef41c8c56     TabularSequencePoint 2026-11-23T00:20:42.7828211Z  None          
             Customer Stats.Customer Stats           TabularRefresh 2026-11-23T00:20:42.8893428Z  None          
             Customer Stats.Customer Stats               ExecuteSql 2026-11-23T00:20:43.5144633Z  None          
Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-23T00:21:10.6867003Z  None          
Model.f92796a2-a826-4e07-899a-ff3c6eceb911 RelationshipBuildPrepare 2026-11-23T00:31:50.0917384Z  None          
Model.7af29c93-a4a1-4082-83d2-9f57ab371736 RelationshipBuildPrepare 2026-11-23T00:31:50.1149371Z  None          
Model.0b5f92d3-53dd-41de-9f8f-6776ebfdcb67 RelationshipBuildPrepare 2026-11-23T00:31:50.1344249Z  None          
Model.6029b9f6-210b-42fb-a96a-2a8bc3fd4d4b RelationshipBuildPrepare 2026-11-23T00:31:50.1504965Z  None          
Model.6b5e0dab-b62f-4ded-8a7b-f2e12bd9c6b5 RelationshipBuildPrepare 2026-11-23T00:31:50.1551594Z  None          
```

Slowest steps:

```
                                                Object OperationDetailName  DurationSec  CpuSec     Rows
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh        666.2   210.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process        646.7   210.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData        642.9   210.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData        150.8   164.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq        148.9   148.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         65.8    29.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         56.9    29.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         51.8    28.6  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba          ExecuteSql         18.9     0.0        0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh         16.3     0.1        0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b          ExecuteSql         15.5     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba     CompressSegment         10.6    19.6        0
```

**Screenshot: the refresh error of v21-pq-group-by on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v21-pq-group-by-resource-governance.png**

## Log

```
2026-11-23T00:18:28Z run 20261123T001753Z-v21-4475: variant=v21-pq-group-by data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-23T00:18:31Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-23T00:18:49Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (13 files)
2026-11-23T00:20:21Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T00:20:21Z F64-NE-api: SQL source bound to the shared connection
2026-11-23T00:20:39Z F64-NE-api: model size in memory before the refresh: 92.1 MB
2026-11-23T00:20:39Z F64-NE-api: refresh started, request 9f6b8855-3c21-4a77-be4c-15282fd1786d
2026-11-23T00:50:24Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-23T00:50:24Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-23T00:52:00Z F64-NE-api: ExecutionMetrics event found
```
