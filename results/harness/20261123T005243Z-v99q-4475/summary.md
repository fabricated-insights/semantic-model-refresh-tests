# Harness run 20261123T005243Z-v99q-4475

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 015506ad-a973-492e-9fa0-f6d19405cf6b
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 25,422 MB, Power Query 24,066 MB, duration 30 min, CPU 4,998 s, rows 215,496,424, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 8a18a120-a335-4c3d-a5ad-f8978dd4d453, 2026-11-23T00:56:07.66 to 2026-11-23T01:25:46.883, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-api data-10m-v1: failed, peak 4,915 MB (2026-11-21T21:16:39Z).
  - Peak change: +20,507 MB (+417.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 25,422 MB vs 1,659 MB (+23,763 MB), Power Query 24,066 MB vs 1,477 MB, model 114 MB vs 778 MB.
- Model size in memory when the full refresh started: 127 MB. The refresh may use the SKU maximum minus this: 25,473 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,939 MB: OVER (865%); F16 4,993 MB: OVER (509%); F32 10,113 MB: OVER (251%); F64 25,473 MB: fits (100%); PPU 102,273 MB: fits (25%); F2-csv 2,939 MB: OVER (865%); F2-sql 2,939 MB: OVER (865%); F64-NE 25,473 MB: fits (100%); F64-NE-csv 25,473 MB: fits (100%); F64-NE-api 25,473 MB: fits (100%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25466 MB, memory limit 25442 MB, database size before command execution 157 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                    Object      OperationDetailName                        Began Ended EndStatus
             Customer Stats.Customer Stats           TabularRefresh   2026-11-23T00:56:10.80878Z  None          
             Customer Stats.Customer Stats               ExecuteSql 2026-11-23T00:56:11.4059325Z  None          
Model.15d460ac-5121-4fa3-9240-b70400d77763 RelationshipBuildPrepare 2026-11-23T00:56:15.8869252Z  None          
Model.55fa90e1-00c5-4666-8bc8-dde516c69228 RelationshipBuildPrepare 2026-11-23T00:56:15.8940306Z  None          
Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-23T00:56:17.4211002Z  None          
Model.7a71d08b-0c26-46a2-b754-69b8e39a97f9 RelationshipBuildPrepare 2026-11-23T00:57:33.7342249Z  None          
Model.f92796a2-a826-4e07-899a-ff3c6eceb911 RelationshipBuildPrepare 2026-11-23T01:21:58.0726617Z  None          
Model.7af29c93-a4a1-4082-83d2-9f57ab371736 RelationshipBuildPrepare 2026-11-23T01:21:58.1291317Z  None          
Model.0b5f92d3-53dd-41de-9f8f-6776ebfdcb67 RelationshipBuildPrepare 2026-11-23T01:21:58.1361402Z  None          
Model.6b5e0dab-b62f-4ded-8a7b-f2e12bd9c6b5 RelationshipBuildPrepare 2026-11-23T01:21:58.1563646Z  None          
Model.6029b9f6-210b-42fb-a96a-2a8bc3fd4d4b RelationshipBuildPrepare 2026-11-23T01:21:58.1665681Z  None          
```

Slowest steps:

```
                                                Object OperationDetailName  DurationSec  CpuSec     Rows
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh       1547.2   239.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process       1543.2   239.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData       1540.3   239.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData        125.0   146.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq        122.0   121.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         82.0    28.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         77.2    28.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         72.6    28.0  1679846
                                Sales.Sales Line Label      TabularRefresh         57.6    57.3        0
                                   Sales.Customer Name      TabularRefresh         44.9    38.9        0
                         Sales.Customer Lifetime Sales      TabularRefresh         22.7    17.5        0
                                    Sales.Product Name      TabularRefresh         18.6    18.4        0
```

**Screenshot: the refresh error of v99q-customer-stats on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v99q-customer-stats-resource-governance.png**

## Log

```
2026-11-23T00:53:29Z run 20261123T005243Z-v99q-4475: variant=v99q-customer-stats data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-23T00:53:32Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-23T00:54:08Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (17 files)
2026-11-23T00:55:40Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-10m-v1, SourceType csv
2026-11-23T00:55:40Z F64-NE-api: SQL source bound to the shared connection
2026-11-23T00:56:07Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-23T00:56:07Z F64-NE-api: refresh started, request 8a18a120-a335-4c3d-a5ad-f8978dd4d453
2026-11-23T01:26:22Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-23T01:26:22Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-23T01:27:12Z F64-NE-api: ExecutionMetrics event found
```
