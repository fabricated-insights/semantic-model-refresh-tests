# Harness run 20261123T213542Z-v19a-5ac6

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: f1b4a87f-2f3c-438b-85ff-ef0179a77816
- Refresh parallelism requested: 6

## F64

- Result: **failed** (M evaluation memory limit)
- Peak 3,471 MB, Power Query 3,355 MB, duration 7 min, CPU 466 s, rows 2,561,140, model n/a (no size)
- Refresh request e5136227-c199-4d37-98fd-a8fb40ffd25b, 2026-11-23T21:36:52.833 to 2026-11-23T21:43:49.81, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v19a-rfm-only on F64 data-1m-v1: failed, peak 3,491 MB (2026-11-23T17:36:34Z).
  - Peak change: -20 MB (-0.6%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 3,471 MB vs 667 MB (+2,804 MB), Power Query 3,355 MB vs 592 MB, model n/a vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (113%); F16 5,120 MB: fits (68%); F32 10,240 MB: fits (34%); F64 25,600 MB: fits (14%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (113%); F2-sql 3,066 MB: OVER (113%); F64-NE 25,600 MB: fits (14%); F64-NE-csv 25,600 MB: fits (14%); F64-NE-api 25,600 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 3828.
Used features: (none).;Container exited unexpectedly with code 0x0000DEAD. PID: 3828.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 3828.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 3828..
```

Steps running or failed when it stopped:

```
                                    Object      OperationDetailName                        Began Ended EndStatus
      b14b149e-b062-4128-955f-42f5effa6126     TabularSequencePoint 2026-11-23T21:36:54.7701787Z  None          
           PQ Customer RFM.PQ Customer RFM           TabularRefresh 2026-11-23T21:36:54.8258066Z  None          
           PQ Customer RFM.PQ Customer RFM               ExecuteSql 2026-11-23T21:36:54.9410506Z  None          
Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-23T21:36:56.2265674Z  None          
Model.0b5f92d3-53dd-41de-9f8f-6776ebfdcb67 RelationshipBuildPrepare 2026-11-23T21:37:31.5324103Z  None          
Model.f92796a2-a826-4e07-899a-ff3c6eceb911 RelationshipBuildPrepare 2026-11-23T21:37:31.5331809Z  None          
Model.6029b9f6-210b-42fb-a96a-2a8bc3fd4d4b RelationshipBuildPrepare 2026-11-23T21:37:31.5526267Z  None          
Model.7af29c93-a4a1-4082-83d2-9f57ab371736 RelationshipBuildPrepare 2026-11-23T21:37:31.5544098Z  None          
Model.6b5e0dab-b62f-4ded-8a7b-f2e12bd9c6b5 RelationshipBuildPrepare 2026-11-23T21:37:31.5696386Z  None          
```

Slowest steps:

```
                                                Object OperationDetailName  DurationSec  CpuSec    Rows
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         36.7    10.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         35.6    10.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         35.4    10.8 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData          6.2     7.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq          6.1     6.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh          2.3     1.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          1.7     1.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          1.6     1.0  104990
  Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          0.9     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba          ExecuteSql          0.9     0.0       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh          0.8     0.0       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc          ExecuteSql          0.8     0.0       0
```

**Screenshot: the refresh error of v19a-rfm-only on F64 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-23T21:36:19Z run 20261123T213542Z-v19a-5ac6: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T21:36:32Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T21:36:34Z F64: v19a-rfm-only is b14b149e-b062-4128-955f-42f5effa6126, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T21:36:52Z F64: model size in memory before the refresh: 0.0 MB
2026-11-23T21:36:53Z F64: refresh started, request e5136227-c199-4d37-98fd-a8fb40ffd25b
2026-11-23T21:44:04Z F64: refresh failed (Failed) M evaluation memory limit
2026-11-23T21:44:04Z F64: monitoring database Monitoring KQL database
2026-11-23T21:46:41Z F64: ExecutionMetrics event found
```
