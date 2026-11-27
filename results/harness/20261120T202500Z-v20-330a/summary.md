# Harness run 20261120T202500Z-v20-330a

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 4a669333-2f46-417a-8c73-9a822d21a44d
- Refresh parallelism requested: 6

## F64

- Result: **failed** (resource governance)
- Peak 25,380 MB, Power Query 25,266 MB, duration 33 min, CPU 2,759 s, rows 1,786,905, model n/a (no size)
- Refresh request a045386a-846d-4ad5-825b-22f602ddcde9, 2026-11-20T20:26:05.623 to 2026-11-20T20:59:14.707, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v20-pq-sort on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 25,380 MB vs 1,841 MB (+23,539 MB), Power Query 25,266 MB vs 1,707 MB, model n/a vs 778 MB.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (846%); F16 5,055 MB: OVER (502%); F32 10,175 MB: OVER (249%); F64 25,535 MB: fits (99%); PPU 102,335 MB: fits (25%); F2-csv 3,001 MB: OVER (846%); F2-sql 3,001 MB: OVER (846%); F64-NE 25,535 MB: fits (99%); F64-NE-csv 25,535 MB: fits (99%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25525 MB, memory limit 25510 MB, database size before command execution 89 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                          Object           OperationDetailName                        Began Ended EndStatus
            d6f42335-d4fb-411e-9ca5-a063e204bb89          TabularSequencePoint 2026-11-20T20:26:09.2630144Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba                TabularRefresh 2026-11-20T20:26:09.3563799Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba                    ExecuteSql 2026-11-20T20:26:09.4605254Z  None          
      Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f      RelationshipBuildPrepare 2026-11-20T20:26:12.5597765Z  None          
                                                                      Rollback 2026-11-20T20:59:14.4953763Z  None          
                                                                        Commit 2026-11-20T20:59:14.9632302Z  None          
            d6f42335-d4fb-411e-9ca5-a063e204bb89                 TabularCommit 2026-11-20T20:59:14.9637175Z  None          
            d6f42335-d4fb-411e-9ca5-a063e204bb89 MetadataTraversalDuringBackup 2026-11-20T20:59:15.2449971Z  None          
            d6f42335-d4fb-411e-9ca5-a063e204bb89                        Backup  2026-11-20T20:59:15.252654Z  None          
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         49.4    27.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process         45.0    27.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData         41.0    26.5 1679846
                                                           Customer.Name      TabularRefresh          6.7     0.0       0
                                                        Customer.Address      TabularRefresh          5.7     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          4.3     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            VertiPaq          3.5     3.5       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          3.2     0.6       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh          2.6     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh          2.5     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          2.5     0.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be          ExecuteSql          2.3     0.0       0
```

**Screenshot: the refresh error of v20-pq-sort on F64 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-v20-pq-sort-resource-governance.png**

## Log

```
2026-11-20T20:25:34Z run 20261120T202500Z-v20-330a: variant=v20-pq-sort data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T20:25:47Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T20:25:49Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T20:26:05Z F64: model size in memory before the refresh: 65.3 MB
2026-11-20T20:26:05Z F64: refresh started, request a045386a-846d-4ad5-825b-22f602ddcde9
2026-11-20T20:59:21Z F64: refresh failed (Failed) resource governance
2026-11-20T20:59:22Z F64: monitoring database Monitoring KQL database
2026-11-20T21:01:11Z F64: ExecutionMetrics event found
```
