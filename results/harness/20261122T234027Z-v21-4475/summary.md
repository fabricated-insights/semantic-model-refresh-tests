# Harness run 20261122T234027Z-v21-4475

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: ce5134fe-0bc0-47d4-8507-6c0756cea1ae
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 25,441 MB, Power Query 24,521 MB, duration 28 min, CPU 4,614 s, rows 25,506,840, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request a954193f-0c86-463b-b588-a6d4be852192, 2026-11-22T23:46:43.3 to 2026-11-23T00:15:06.897, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-api data-10m-v1: refreshed, peak 25,255 MB (2026-11-21T20:56:49Z).
  - Peak change: +186 MB (+0.7%).
  - **FLAG: result changed from refreshed to failed**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 25,441 MB vs 1,659 MB (+23,782 MB), Power Query 24,521 MB vs 1,477 MB, model 85 MB vs 778 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (855%); F16 5,028 MB: OVER (506%); F32 10,148 MB: OVER (251%); F64 25,508 MB: fits (100%); PPU 102,308 MB: fits (25%); F2-csv 2,974 MB: OVER (855%); F2-sql 2,974 MB: OVER (855%); F64-NE 25,508 MB: fits (100%); F64-NE-csv 25,508 MB: fits (100%); F64-NE-api 25,508 MB: fits (100%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25504 MB, memory limit 25481 MB, database size before command execution 118 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                    Object      OperationDetailName                        Began Ended EndStatus
             Customer Stats.Customer Stats           TabularRefresh 2026-11-22T23:46:45.8846306Z  None          
             Customer Stats.Customer Stats               ExecuteSql 2026-11-22T23:46:46.4877441Z  None          
Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-22T23:46:51.8206099Z  None          
Model.f92796a2-a826-4e07-899a-ff3c6eceb911 RelationshipBuildPrepare 2026-11-23T00:12:09.7898503Z  None          
Model.7af29c93-a4a1-4082-83d2-9f57ab371736 RelationshipBuildPrepare 2026-11-23T00:12:09.8138161Z  None          
Model.6029b9f6-210b-42fb-a96a-2a8bc3fd4d4b RelationshipBuildPrepare 2026-11-23T00:12:09.8489629Z  None          
Model.6b5e0dab-b62f-4ded-8a7b-f2e12bd9c6b5 RelationshipBuildPrepare  2026-11-23T00:12:09.854664Z  None          
Model.0b5f92d3-53dd-41de-9f8f-6776ebfdcb67 RelationshipBuildPrepare 2026-11-23T00:12:09.8658384Z  None          
                                                             Commit 2026-11-23T00:15:07.1858011Z  None          
```

Slowest steps:

```
                                                Object OperationDetailName  DurationSec  CpuSec     Rows
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh       1522.0   225.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process       1521.4   225.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData       1517.8   225.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData        156.2   168.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq        154.0   153.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         81.4    29.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         77.5    29.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         72.9    28.8  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba     CompressSegment         10.0    18.2        0
                                    Sales.Order Number      TabularRefresh          7.7     0.0        0
                                         Customer.Name      TabularRefresh          7.6     0.0        0
                                      Customer.Address      TabularRefresh          5.9     0.0        0
```

**Screenshot: the refresh error of v21-pq-group-by on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v21-pq-group-by-resource-governance.png**

## Log

```
2026-11-22T23:43:58Z run 20261122T234027Z-v21-4475: variant=v21-pq-group-by data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T23:44:02Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T23:44:37Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (13 files)
2026-11-22T23:46:09Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T23:46:09Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T23:46:43Z F64-NE-api: model size in memory before the refresh: 92.1 MB
2026-11-22T23:46:43Z F64-NE-api: refresh started, request a954193f-0c86-463b-b588-a6d4be852192
2026-11-23T00:15:28Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-23T00:15:28Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-23T00:17:05Z F64-NE-api: ExecutionMetrics event found
```
