# Harness run 20261124T015459Z-v19a-5ac6

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 4a8860a5-360f-4b28-a432-ef52d6db9228
- Refresh parallelism requested: 2

## F64

- Result: **failed** (M evaluation memory limit)
- Peak 3,431 MB, Power Query 3,315 MB, duration 7 min, CPU 454 s, rows 2,561,140, model n/a (no size)
- Refresh request ab4acde7-a87d-4cb2-801a-b93963a8b635, 2026-11-24T01:57:47.323 to 2026-11-24T02:04:36.59, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v19a-rfm-only on F64 data-1m-v1: failed, peak 3,471 MB (2026-11-23T21:34:56Z).
  - Peak change: -40 MB (-1.2%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (112%); F16 5,120 MB: fits (67%); F32 10,240 MB: fits (34%); F64 25,600 MB: fits (13%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (112%); F2-sql 3,066 MB: OVER (112%); F64-NE 25,600 MB: fits (13%); F64-NE-csv 25,600 MB: fits (13%); F64-NE-api 25,600 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 18884.
Used features: (none).;Container exited unexpectedly with code 0x0000DEAD. PID: 18884.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 18884.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 18884..
```

Steps running or failed when it stopped:

```
                                    Object      OperationDetailName                        Began Ended EndStatus
      b14b149e-b062-4128-955f-42f5effa6126     TabularSequencePoint 2026-11-24T01:57:50.0230942Z  None          
           PQ Customer RFM.PQ Customer RFM           TabularRefresh  2026-11-24T01:57:52.254858Z  None          
           PQ Customer RFM.PQ Customer RFM               ExecuteSql 2026-11-24T01:57:52.2734802Z  None          
Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-24T01:58:27.4018378Z  None          
Model.0b5f92d3-53dd-41de-9f8f-6776ebfdcb67 RelationshipBuildPrepare 2026-11-24T01:58:28.2680707Z  None          
Model.f92796a2-a826-4e07-899a-ff3c6eceb911 RelationshipBuildPrepare 2026-11-24T01:58:28.2723763Z  None          
Model.7af29c93-a4a1-4082-83d2-9f57ab371736 RelationshipBuildPrepare 2026-11-24T01:58:28.2782139Z  None          
Model.6029b9f6-210b-42fb-a96a-2a8bc3fd4d4b RelationshipBuildPrepare 2026-11-24T01:58:28.3138548Z  None          
Model.6b5e0dab-b62f-4ded-8a7b-f2e12bd9c6b5 RelationshipBuildPrepare 2026-11-24T01:58:28.3204994Z  None          
                                                           Rollback 2026-11-24T02:04:36.5190744Z  None          
```

Slowest steps:

```
                                                Object OperationDetailName  DurationSec  CpuSec    Rows
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         34.9    11.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         34.0    11.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         33.7    11.2 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData          5.5     6.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq          5.4     5.4       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh          2.2     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          1.3     0.8  104990
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          1.3     0.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba          ExecuteSql          1.0     0.0       0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh          0.9     0.1       0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b          ExecuteSql          0.7     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          0.7     0.0       0
```

**Screenshot: the refresh error of v19a-rfm-only on F64 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-24T01:57:09Z run 20261124T015459Z-v19a-5ac6: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-24T01:57:21Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-24T01:57:23Z F64: v19a-rfm-only is b14b149e-b062-4128-955f-42f5effa6126, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T01:57:47Z F64: model size in memory before the refresh: 0.0 MB
2026-11-24T01:57:47Z F64: refresh started, request ab4acde7-a87d-4cb2-801a-b93963a8b635
2026-11-24T02:04:58Z F64: refresh failed (Failed) M evaluation memory limit
2026-11-24T02:04:59Z F64: monitoring database Monitoring KQL database
2026-11-24T02:05:49Z F64: ExecutionMetrics event found
```
