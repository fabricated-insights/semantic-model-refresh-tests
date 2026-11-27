# Harness run 20261122T230735Z-v20-4475

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: db8e29b1-275b-49bc-8d02-8dbef47f43a2
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 25,384 MB, Power Query 25,263 MB, duration 27 min, CPU 1,985 s, rows 1,786,905, model n/a (no size)
- Refresh request 5e41063f-b769-4bfd-a4b9-1b7a2d90ed66, 2026-11-22T23:12:02.473 to 2026-11-22T23:38:40.007, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64-NE-api data-10m-v1: failed, peak 25,488 MB (2026-11-22T23:06:49Z).
  - Peak change: -104 MB (-0.4%).
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 25,384 MB vs 1,659 MB (+23,725 MB), Power Query 25,263 MB vs 1,477 MB, model n/a vs 778 MB.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (846%); F16 5,055 MB: OVER (502%); F32 10,175 MB: OVER (249%); F64 25,535 MB: fits (99%); PPU 102,335 MB: fits (25%); F2-csv 3,001 MB: OVER (846%); F2-sql 3,001 MB: OVER (846%); F64-NE 25,535 MB: fits (99%); F64-NE-csv 25,535 MB: fits (99%); F64-NE-api 25,535 MB: fits (99%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25522 MB, memory limit 25510 MB, database size before command execution 89 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                          Object      OperationDetailName                        Began Ended EndStatus
            24584998-2f0b-4aa2-9a4e-3fac81630220     TabularSequencePoint 2026-11-22T23:12:04.1037424Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           TabularRefresh 2026-11-22T23:12:04.2416188Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba               ExecuteSql 2026-11-22T23:12:04.7855479Z  None          
      Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-22T23:12:10.3459753Z  None          
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         50.9    28.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         44.2    28.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         39.9    27.5 1679846
                                                           Customer.Name      TabularRefresh          7.1     0.0       0
                                                        Customer.Address      TabularRefresh          6.2     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          6.1     0.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          6.1     0.0       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh          5.4     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh          5.4     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          5.3     0.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be          ExecuteSql          4.9     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc          ExecuteSql          4.9     0.0       0
```

**Screenshot: the refresh error of v20-pq-sort on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v20-pq-sort-resource-governance.png**

## Log

```
2026-11-22T23:09:52Z run 20261122T230735Z-v20-4475: variant=v20-pq-sort data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T23:09:54Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T23:10:05Z F64-NE-api: updated v20-pq-sort from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (12 files)
2026-11-22T23:11:36Z F64-NE-api: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T23:11:36Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T23:12:02Z F64-NE-api: model size in memory before the refresh: 65.3 MB
2026-11-22T23:12:02Z F64-NE-api: refresh started, request 5e41063f-b769-4bfd-a4b9-1b7a2d90ed66
2026-11-22T23:38:47Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-22T23:38:47Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T23:39:48Z F64-NE-api: ExecutionMetrics event found
```
