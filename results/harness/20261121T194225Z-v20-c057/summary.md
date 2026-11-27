# Harness run 20261121T194225Z-v20-c057

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 7f42b2a2-430e-46d2-81c7-2159940f2ca5
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 25,409 MB, Power Query 25,280 MB, duration 17 min, CPU 1,248 s, rows 1,786,905, model n/a (no size)
- Refresh request 5af3f356-eec3-4b7a-b0b6-c3cbafb87e5f, 2026-11-21T19:44:50.127 to 2026-11-21T20:02:08.063, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v20-pq-sort on F64-NE-api data-10m-v1.
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T17:50:16Z): peak 25,409 MB vs 1,092 MB (+24,317 MB), Power Query 25,280 MB vs 604 MB, model n/a vs 783 MB.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (847%); F16 5,055 MB: OVER (503%); F32 10,175 MB: OVER (250%); F64 25,535 MB: fits (100%); PPU 102,335 MB: fits (25%); F2-csv 3,001 MB: OVER (847%); F2-sql 3,001 MB: OVER (847%); F64-NE 25,535 MB: fits (100%); F64-NE-csv 25,535 MB: fits (100%); F64-NE-api 25,535 MB: fits (100%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25539 MB, memory limit 25511 MB, database size before command execution 88 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                          Object      OperationDetailName                        Began Ended EndStatus
            24584998-2f0b-4aa2-9a4e-3fac81630220     TabularSequencePoint 2026-11-21T19:44:52.1528237Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           TabularRefresh 2026-11-21T19:44:52.2890677Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba               ExecuteSql 2026-11-21T19:44:52.8559295Z  None          
      Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-21T19:45:04.7390089Z  None          
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         59.5    26.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         52.9    26.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         49.1    25.6 1679846
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh         12.5     0.6       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh         12.0     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh         12.0     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh         11.9     0.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be          ExecuteSql         11.2     0.0       0
                                                           Customer.Name      TabularRefresh          6.7     0.0       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18          ExecuteSql          6.0     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc          ExecuteSql          6.0     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          6.0     0.0       0
```

**Screenshot: the refresh error of v20-pq-sort on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v20-pq-sort-resource-governance.png**

## Log

```
2026-11-21T19:42:49Z run 20261121T194225Z-v20-c057: variant=v20-pq-sort data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T19:42:51Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T19:43:01Z F64-NE-api: updated v20-pq-sort from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (12 files)
2026-11-21T19:44:33Z F64-NE-api: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T19:44:33Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T19:44:50Z F64-NE-api: model size in memory before the refresh: 65.3 MB
2026-11-21T19:44:50Z F64-NE-api: refresh started, request 5af3f356-eec3-4b7a-b0b6-c3cbafb87e5f
2026-11-21T20:02:33Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-21T20:02:33Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T20:05:09Z F64-NE-api: ExecutionMetrics event found
```
