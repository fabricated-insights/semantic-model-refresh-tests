# Harness run 20261123T065902Z-v99q-d3fe

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "a669ef2af9c3be846e451d90964c1e160d87d3fe", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 9c6a122d-4f24-4e9b-b1e3-411767f7bfc6
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 25,345 MB, Power Query 24,188 MB, duration 24 min, CPU 3,296 s, rows 215,500,796, model n/a (no size)
- Refresh request 72d38c26-9b36-43cd-ac3d-59b811a025ce, 2026-11-23T07:02:47.78 to 2026-11-23T07:26:55.957, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-api data-10m-v1: failed, peak 25,431 MB (2026-11-23T02:14:51Z).
  - Peak change: -86 MB (-0.3%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 25,345 MB vs 1,659 MB (+23,686 MB), Power Query 24,188 MB vs 1,477 MB, model n/a vs 778 MB.
- Model size in memory when the full refresh started: 127 MB. The refresh may use the SKU maximum minus this: 25,473 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,939 MB: OVER (862%); F16 4,993 MB: OVER (508%); F32 10,113 MB: OVER (251%); F64 25,473 MB: fits (99%); PPU 102,273 MB: fits (25%); F2-csv 2,939 MB: OVER (862%); F2-sql 2,939 MB: OVER (862%); F64-NE 25,473 MB: fits (99%); F64-NE-csv 25,473 MB: fits (99%); F64-NE-api 25,473 MB: fits (99%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25597 MB, memory limit 25442 MB, database size before command execution 157 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25597 MB, memory limit 25442 MB, database size before command execution 157 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                    Object      OperationDetailName                        Began Ended EndStatus
      24ce3bd1-f437-468e-b75f-65f35bd91c65     TabularSequencePoint 2026-11-23T07:02:48.8042916Z  None          
             Customer Stats.Customer Stats           TabularRefresh 2026-11-23T07:03:02.4264995Z  None          
             Customer Stats.Customer Stats               ExecuteSql 2026-11-23T07:03:02.4827597Z  None          
Model.15d460ac-5121-4fa3-9240-b70400d77763 RelationshipBuildPrepare 2026-11-23T07:03:02.6004015Z  None          
Model.55fa90e1-00c5-4666-8bc8-dde516c69228 RelationshipBuildPrepare 2026-11-23T07:03:02.6060775Z  None          
Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-23T07:03:02.9150465Z  None          
Model.7a71d08b-0c26-46a2-b754-69b8e39a97f9 RelationshipBuildPrepare  2026-11-23T07:03:53.689666Z  None          
Model.f92796a2-a826-4e07-899a-ff3c6eceb911 RelationshipBuildPrepare 2026-11-23T07:15:24.0215975Z  None          
Model.7af29c93-a4a1-4082-83d2-9f57ab371736 RelationshipBuildPrepare 2026-11-23T07:15:24.0440496Z  None          
Model.0b5f92d3-53dd-41de-9f8f-6776ebfdcb67 RelationshipBuildPrepare 2026-11-23T07:15:24.0520715Z  None          
Model.6029b9f6-210b-42fb-a96a-2a8bc3fd4d4b RelationshipBuildPrepare 2026-11-23T07:15:24.0660123Z  None          
Model.6b5e0dab-b62f-4ded-8a7b-f2e12bd9c6b5 RelationshipBuildPrepare 2026-11-23T07:15:24.0712181Z  None          
```

Slowest steps:

```
                                                Object OperationDetailName  DurationSec  CpuSec     Rows
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh        755.0   168.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process        746.9   168.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData        744.6   168.7 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData         93.1   109.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq         90.8    90.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         63.9    21.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         55.8    21.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         51.8    21.2  1679846
                                Sales.Sales Line Label      TabularRefresh         44.4    44.0        0
                                   Sales.Customer Name      TabularRefresh         33.1    28.0        0
                         Sales.Customer Lifetime Sales      TabularRefresh         16.6    12.6        0
                                    Sales.Product Name      TabularRefresh         14.5    14.1        0
```

**Screenshot: the refresh error of v99q-customer-stats on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v99q-customer-stats-resource-governance.png**

## Log

```
2026-11-23T06:59:54Z run 20261123T065902Z-v99q-d3fe: variant=v99q-customer-stats data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "a669ef2af9c3be846e451d90964c1e160d87d3fe", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=d3feac6b-6985-448b-b06b-95a31c146f5c
2026-11-23T06:59:57Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-23T07:00:33Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (17 files)
2026-11-23T07:02:05Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-10m-v1, SourceType sql
2026-11-23T07:02:05Z F64-NE-api: SQL source bound to the shared connection
2026-11-23T07:02:47Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-23T07:02:47Z F64-NE-api: refresh started, request 72d38c26-9b36-43cd-ac3d-59b811a025ce
2026-11-23T07:27:02Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-23T07:27:03Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-23T07:28:39Z F64-NE-api: ExecutionMetrics event found
```
