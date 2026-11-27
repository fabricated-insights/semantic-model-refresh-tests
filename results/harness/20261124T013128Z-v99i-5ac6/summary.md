# Harness run 20261124T013128Z-v99i-5ac6

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 204dabf2-5c20-4ffa-8d4d-70bce37c587c
- Refresh parallelism requested: 6

## F64

- Result: **failed** (resource governance)
- Peak 24,882 MB, Power Query 24,939 MB, duration 8 min, CPU 1,715 s, rows 10,621,017, model n/a (no size)
- Refresh request 4b968c76-2aa8-4fbb-8890-61b682bd22be, 2026-11-24T01:32:49.577 to 2026-11-24T01:40:30.547, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on F64 data-1m-v1: failed, peak 24,880 MB (2026-11-23T21:11:54Z).
  - Peak change: +2 MB (+0.0%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 24,882 MB vs 667 MB (+24,215 MB), Power Query 24,939 MB vs 592 MB, model n/a vs 73 MB.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 24,937 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,403 MB: OVER (1035%); F16 4,457 MB: OVER (558%); F32 9,577 MB: OVER (260%); F64 24,937 MB: fits (100%); PPU 101,737 MB: fits (24%); F2-csv 2,403 MB: OVER (1035%); F2-sql 2,403 MB: OVER (1035%); F64-NE 24,937 MB: fits (100%); F64-NE-csv 24,937 MB: fits (100%); F64-NE-api 24,937 MB: fits (100%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 24888 MB, memory limit 24888 MB, database size before command execution 711 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 24888 MB, memory limit 24888 MB, database size before command execution 711 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The command has been canceled.. The exception was raised by the IDataReader interface. Please review the error message and provider documentation for further information and corrective action.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 24888 MB, memory limit 24888 MB, database size before command execution 711 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                          Object      OperationDetailName                        Began Ended EndStatus
            fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056     TabularSequencePoint  2026-11-24T01:32:51.711502Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           TabularRefresh 2026-11-24T01:32:51.9430843Z  None          
                   Customer Stats.Customer Stats           TabularRefresh 2026-11-24T01:32:51.9589828Z  None          
                           Sales Flat.Sales Flat           TabularRefresh 2026-11-24T01:32:51.9736916Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba               ExecuteSql 2026-11-24T01:32:52.1139925Z  None          
                           Sales Flat.Sales Flat               ExecuteSql 2026-11-24T01:32:52.1199702Z  None          
      Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-24T01:32:56.8511225Z  None          
      Model.15d460ac-5121-4fa3-9240-b70400d77763 RelationshipBuildPrepare 2026-11-24T01:32:56.9867715Z  None          
      Model.55fa90e1-00c5-4666-8bc8-dde516c69228 RelationshipBuildPrepare 2026-11-24T01:32:56.9923551Z  None          
      Model.7a71d08b-0c26-46a2-b754-69b8e39a97f9 RelationshipBuildPrepare 2026-11-24T01:33:04.9864605Z  None          
                   Customer Stats.Customer Stats                  Process 2026-11-24T01:40:05.8188955Z  None          
                   Customer Stats.Customer Stats                 ReadData  2026-11-24T01:40:05.820473Z  None          
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec     Rows
                                           Customer Stats.Customer Stats          ExecuteSql        433.7     0.0        0
                                     Product Date Grid.Product Date Grid            VertiPaq         13.5    13.4        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         12.1     2.5        0
                                     Product Date Grid.Product Date Grid      TabularRefresh          9.4     8.9        0
                                     Product Date Grid.Product Date Grid             Process          9.4     8.9        0
                                     Product Date Grid.Product Date Grid            ReadData          8.9     8.8 10113306
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          7.9     2.4        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          7.8     2.4   104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          4.8     0.7        0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh          4.0     0.1        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          4.0     0.0        0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc          ExecuteSql          3.8     0.0        0
```

**Screenshot: the refresh error of v99i-buffer-stg-sales on F64 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-v99i-buffer-stg-sales-resource-governance.png**

## Log

```
2026-11-24T01:32:13Z run 20261124T013128Z-v99i-5ac6: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-24T01:32:27Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-24T01:32:29Z F64: v99i-buffer-stg-sales is fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T01:32:49Z F64: model size in memory before the refresh: 662.8 MB
2026-11-24T01:32:49Z F64: refresh started, request 4b968c76-2aa8-4fbb-8890-61b682bd22be
2026-11-24T01:40:31Z F64: refresh failed (Failed) resource governance
2026-11-24T01:40:31Z F64: monitoring database Monitoring KQL database
2026-11-24T01:42:07Z F64: ExecutionMetrics event found
```
