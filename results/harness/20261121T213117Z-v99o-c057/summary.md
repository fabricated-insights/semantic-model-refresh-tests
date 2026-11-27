# Harness run 20261121T213117Z-v99o-c057

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 5409ca67-b221-4cbc-a99f-6ce74d9644b2
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 25,221 MB, Power Query 25,236 MB, duration 17 min, CPU 1,261 s, rows 2,017,009, model n/a (no size)
- Refresh request c9b28a21-9f9e-4790-af46-a713adff959a, 2026-11-21T21:34:02.777 to 2026-11-21T21:51:31.823, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99o-sorts on F64-NE-api data-10m-v1.
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T17:50:16Z): peak 25,221 MB vs 1,092 MB (+24,129 MB), Power Query 25,236 MB vs 604 MB, model n/a vs 783 MB.
- Model size in memory when the full refresh started: 99 MB. The refresh may use the SKU maximum minus this: 25,501 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,967 MB: OVER (850%); F16 5,021 MB: OVER (502%); F32 10,141 MB: OVER (249%); F64 25,501 MB: fits (99%); PPU 102,301 MB: fits (25%); F2-csv 2,967 MB: OVER (850%); F2-sql 2,967 MB: OVER (850%); F64-NE 25,501 MB: fits (99%); F64-NE-csv 25,501 MB: fits (99%); F64-NE-api 25,501 MB: fits (99%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25500 MB, memory limit 25475 MB, database size before command execution 124 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                          Object      OperationDetailName                        Began Ended EndStatus
            cb700bff-9d18-48b8-92d9-3119c94eb1ad     TabularSequencePoint 2026-11-21T21:34:06.0070468Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           TabularRefresh 2026-11-21T21:34:06.2114215Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba               ExecuteSql 2026-11-21T21:34:06.5607277Z  None          
      Model.15d460ac-5121-4fa3-9240-b70400d77763 RelationshipBuildPrepare 2026-11-21T21:34:20.5202557Z  None          
      Model.55fa90e1-00c5-4666-8bc8-dde516c69228 RelationshipBuildPrepare 2026-11-21T21:34:20.5266408Z  None          
      Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-21T21:34:21.0435299Z  None          
      Model.7a71d08b-0c26-46a2-b754-69b8e39a97f9 RelationshipBuildPrepare 2026-11-21T21:35:14.6233702Z  None          
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         68.2    27.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         59.4    27.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         55.2    26.6 1679846
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh         14.8     0.7       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh         14.4     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh         14.3     0.2       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh         14.2     0.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be          ExecuteSql         13.8     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          8.4     0.0       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18          ExecuteSql          8.4     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc          ExecuteSql          8.3     0.0       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b          ExecuteSql          8.3     0.0       0
```

**Screenshot: the refresh error of v99o-sorts on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v99o-sorts-resource-governance.png**

## Log

```
2026-11-21T21:31:52Z run 20261121T213117Z-v99o-c057: variant=v99o-sorts data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T21:31:55Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T21:32:14Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (16 files)
2026-11-21T21:33:45Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T21:33:45Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T21:34:02Z F64-NE-api: model size in memory before the refresh: 99.0 MB
2026-11-21T21:34:02Z F64-NE-api: refresh started, request c9b28a21-9f9e-4790-af46-a713adff959a
2026-11-21T21:51:45Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-21T21:51:45Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T21:53:21Z F64-NE-api: ExecutionMetrics event found
```
