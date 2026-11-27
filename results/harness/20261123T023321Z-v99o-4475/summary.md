# Harness run 20261123T023321Z-v99o-4475

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: a0437737-c62b-4937-939a-4274dfb2615e
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 25,431 MB, Power Query 25,290 MB, duration 28 min, CPU 2,112 s, rows 2,017,009, model n/a (no size)
- Refresh request 1f696224-96af-4154-b5c0-38a709f71141, 2026-11-23T02:38:28.32 to 2026-11-23T03:06:07.133, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99o-sorts on F64-NE-api data-10m-v1: failed, peak 25,464 MB (2026-11-23T02:32:55Z).
  - Peak change: -33 MB (-0.1%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 25,431 MB vs 1,659 MB (+23,772 MB), Power Query 25,290 MB vs 1,477 MB, model n/a vs 778 MB.
- Model size in memory when the full refresh started: 99 MB. The refresh may use the SKU maximum minus this: 25,501 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,967 MB: OVER (857%); F16 5,021 MB: OVER (506%); F32 10,141 MB: OVER (251%); F64 25,501 MB: fits (100%); PPU 102,301 MB: fits (25%); F2-csv 2,967 MB: OVER (857%); F2-sql 2,967 MB: OVER (857%); F64-NE 25,501 MB: fits (100%); F64-NE-csv 25,501 MB: fits (100%); F64-NE-api 25,501 MB: fits (100%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25554 MB, memory limit 25473 MB, database size before command execution 126 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                          Object      OperationDetailName                        Began Ended EndStatus
            cb700bff-9d18-48b8-92d9-3119c94eb1ad     TabularSequencePoint 2026-11-23T02:38:31.3812018Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           TabularRefresh 2026-11-23T02:38:31.5025883Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba               ExecuteSql 2026-11-23T02:38:31.8073049Z  None          
      Model.15d460ac-5121-4fa3-9240-b70400d77763 RelationshipBuildPrepare 2026-11-23T02:38:35.9362998Z  None          
      Model.55fa90e1-00c5-4666-8bc8-dde516c69228 RelationshipBuildPrepare 2026-11-23T02:38:35.9581222Z  None          
      Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-23T02:38:37.1077576Z  None          
      Model.7a71d08b-0c26-46a2-b754-69b8e39a97f9 RelationshipBuildPrepare 2026-11-23T02:39:28.5464695Z  None          
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         56.7    27.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         50.7    26.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         45.9    26.5 1679846
                                                           Customer.Name      TabularRefresh          7.4     0.0       0
                                                        Customer.Address      TabularRefresh          6.3     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          5.6     0.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          5.6     0.0       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh          4.4     0.2       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be          ExecuteSql          4.4     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh          4.3     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          4.3     0.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            VertiPaq          4.2     4.2       0
```

**Screenshot: the refresh error of v99o-sorts on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v99o-sorts-resource-governance.png**

## Log

```
2026-11-23T02:35:52Z run 20261123T023321Z-v99o-4475: variant=v99o-sorts data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-23T02:35:54Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-23T02:36:13Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (16 files)
2026-11-23T02:37:45Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T02:37:45Z F64-NE-api: SQL source bound to the shared connection
2026-11-23T02:38:28Z F64-NE-api: model size in memory before the refresh: 99.0 MB
2026-11-23T02:38:28Z F64-NE-api: refresh started, request 1f696224-96af-4154-b5c0-38a709f71141
2026-11-23T03:06:13Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-23T03:06:13Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-23T03:09:02Z F64-NE-api: ExecutionMetrics event found
```
