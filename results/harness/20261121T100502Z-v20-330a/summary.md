# Harness run 20261121T100502Z-v20-330a

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 976a7850-930a-43a9-94ae-ea262b37bd1b
- Refresh parallelism requested: 6

## F64

- Result: **failed** (resource governance)
- Peak 25,436 MB, Power Query 25,391 MB, duration 19 min, CPU 1,457 s, rows 1,786,905, model n/a (no size)
- Refresh request 10a55f2b-b423-46cc-bff6-4ca56a243f7e, 2026-11-21T10:06:08.66 to 2026-11-21T10:25:10.26, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64 data-10m-v1: failed, peak 25,425 MB (2026-11-21T03:41:20Z).
  - Peak change: +11 MB (+0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 25,436 MB vs 1,649 MB (+23,787 MB), Power Query 25,391 MB vs 1,417 MB, model n/a vs 778 MB.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (848%); F16 5,055 MB: OVER (503%); F32 10,175 MB: OVER (250%); F64 25,535 MB: fits (100%); PPU 102,335 MB: fits (25%); F2-csv 3,001 MB: OVER (848%); F2-sql 3,001 MB: OVER (848%); F64-NE 25,535 MB: fits (100%); F64-NE-csv 25,535 MB: fits (100%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25650 MB, memory limit 25511 MB, database size before command execution 88 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                          Object      OperationDetailName                        Began Ended EndStatus
            d6f42335-d4fb-411e-9ca5-a063e204bb89     TabularSequencePoint 2026-11-21T10:06:09.9541477Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           TabularRefresh 2026-11-21T10:06:10.0253727Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba               ExecuteSql  2026-11-21T10:06:10.150805Z  None          
      Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-21T10:06:11.0291651Z  None          
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         24.9    13.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         23.6    13.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         21.3    13.0 1679846
                                                           Customer.Name      TabularRefresh          3.7     0.0       0
                                                        Customer.Address      TabularRefresh          3.2     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            VertiPaq          1.9     2.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          1.2     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          1.0     0.3       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh          0.7     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh          0.6     0.0       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          0.6     0.1       0
                                                       Customer.Zip Code      TabularRefresh          0.6     0.0       0
```

**Screenshot: the refresh error of v20-pq-sort on F64 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-v20-pq-sort-resource-governance.png**

## Log

```
2026-11-21T10:05:35Z run 20261121T100502Z-v20-330a: variant=v20-pq-sort data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T10:05:47Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T10:05:50Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T10:06:08Z F64: model size in memory before the refresh: 65.3 MB
2026-11-21T10:06:08Z F64: refresh started, request 10a55f2b-b423-46cc-bff6-4ca56a243f7e
2026-11-21T10:25:21Z F64: refresh failed (Failed) resource governance
2026-11-21T10:25:22Z F64: monitoring database Monitoring KQL database
2026-11-21T10:27:58Z F64: ExecutionMetrics event found
```
