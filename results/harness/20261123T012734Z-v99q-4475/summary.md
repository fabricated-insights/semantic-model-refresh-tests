# Harness run 20261123T012734Z-v99q-4475

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 2c472e80-49c5-4e53-834d-0780b056b9d1
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 25,431 MB, Power Query 24,064 MB, duration 42 min, CPU 5,098 s, rows 215,496,424, model n/a (no size)
- Refresh request 3ca26230-9769-4bc8-80b4-9671defc46f2, 2026-11-23T01:32:00.773 to 2026-11-23T02:13:52.85, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-api data-10m-v1: failed, peak 25,422 MB (2026-11-23T01:27:14Z).
  - Peak change: +9 MB (+0.0%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 25,431 MB vs 1,659 MB (+23,772 MB), Power Query 24,064 MB vs 1,477 MB, model n/a vs 778 MB.
- Model size in memory when the full refresh started: 127 MB. The refresh may use the SKU maximum minus this: 25,473 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,939 MB: OVER (865%); F16 4,993 MB: OVER (509%); F32 10,113 MB: OVER (251%); F64 25,473 MB: fits (100%); PPU 102,273 MB: fits (25%); F2-csv 2,939 MB: OVER (865%); F2-sql 2,939 MB: OVER (865%); F64-NE 25,473 MB: fits (100%); F64-NE-csv 25,473 MB: fits (100%); F64-NE-api 25,473 MB: fits (100%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25464 MB, memory limit 25444 MB, database size before command execution 155 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                    Object      OperationDetailName                        Began Ended EndStatus
      24ce3bd1-f437-468e-b75f-65f35bd91c65     TabularSequencePoint 2026-11-23T01:32:03.1360972Z  None          
             Customer Stats.Customer Stats           TabularRefresh 2026-11-23T01:32:07.3256809Z  None          
             Customer Stats.Customer Stats               ExecuteSql 2026-11-23T01:32:07.4014345Z  None          
Model.15d460ac-5121-4fa3-9240-b70400d77763 RelationshipBuildPrepare 2026-11-23T01:32:07.5299088Z  None          
Model.55fa90e1-00c5-4666-8bc8-dde516c69228 RelationshipBuildPrepare 2026-11-23T01:32:07.5411824Z  None          
Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-23T01:32:07.9147797Z  None          
Model.7a71d08b-0c26-46a2-b754-69b8e39a97f9 RelationshipBuildPrepare 2026-11-23T01:33:03.7517412Z  None          
Model.f92796a2-a826-4e07-899a-ff3c6eceb911 RelationshipBuildPrepare 2026-11-23T01:43:17.0591234Z  None          
Model.0b5f92d3-53dd-41de-9f8f-6776ebfdcb67 RelationshipBuildPrepare 2026-11-23T01:43:17.1033087Z  None          
Model.7af29c93-a4a1-4082-83d2-9f57ab371736 RelationshipBuildPrepare 2026-11-23T01:43:17.1299817Z  None          
Model.6029b9f6-210b-42fb-a96a-2a8bc3fd4d4b RelationshipBuildPrepare 2026-11-23T01:43:17.1444504Z  None          
Model.6b5e0dab-b62f-4ded-8a7b-f2e12bd9c6b5 RelationshipBuildPrepare  2026-11-23T01:43:17.156174Z  None          
```

Slowest steps:

```
                                                Object OperationDetailName  DurationSec  CpuSec     Rows
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh        673.3   239.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process        662.8   239.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData        659.4   239.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData        127.0   147.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq        124.2   124.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         59.2    31.9        0
                                Sales.Sales Line Label      TabularRefresh         57.3    57.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         54.2    31.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         49.5    31.2  1679846
                                   Sales.Customer Name      TabularRefresh         46.2    40.2        0
                         Sales.Customer Lifetime Sales      TabularRefresh         23.7    18.2        0
                                    Sales.Product Name      TabularRefresh         18.4    18.2        0
```

**Screenshot: the refresh error of v99q-customer-stats on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v99q-customer-stats-resource-governance.png**

## Log

```
2026-11-23T01:29:40Z run 20261123T012734Z-v99q-4475: variant=v99q-customer-stats data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-23T01:29:43Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-23T01:30:02Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (17 files)
2026-11-23T01:31:34Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T01:31:34Z F64-NE-api: SQL source bound to the shared connection
2026-11-23T01:32:00Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-23T01:32:00Z F64-NE-api: refresh started, request 3ca26230-9769-4bc8-80b4-9671defc46f2
2026-11-23T02:14:17Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-23T02:14:17Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-23T02:14:48Z F64-NE-api: ExecutionMetrics event found
```
