# Harness run 20261124T014242Z-v19a-5ac6

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: c6ff45bd-0ddf-4f2e-88f6-5c1f04b9dd3e
- Refresh parallelism requested: 1

## F64

- Result: **failed** (M evaluation memory limit)
- Peak 3,492 MB, Power Query 3,429 MB, duration 7 min, CPU 446 s, rows 2,456,150, model n/a (no size)
- Refresh request 91cfe0c0-d465-4cc7-a54b-c153e00391a8, 2026-11-24T01:45:58.663 to 2026-11-24T01:53:26.47, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v19a-rfm-only on F64 data-1m-v1: failed, peak 3,318 MB (2026-11-23T21:23:11Z).
  - Peak change: +174 MB (+5.2%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (114%); F16 5,120 MB: fits (68%); F32 10,240 MB: fits (34%); F64 25,600 MB: fits (14%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (114%); F2-sql 3,066 MB: OVER (114%); F64-NE 25,600 MB: fits (14%); F64-NE-csv 25,600 MB: fits (14%); F64-NE-api 25,600 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 16144.
Used features: (none).;Container exited unexpectedly with code 0x0000DEAD. PID: 16144.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 16144.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 16144..
```

Steps running or failed when it stopped:

```
                              Object  OperationDetailName                        Began Ended EndStatus
b14b149e-b062-4128-955f-42f5effa6126 TabularSequencePoint 2026-11-24T01:46:00.2358344Z  None          
     PQ Customer RFM.PQ Customer RFM       TabularRefresh 2026-11-24T01:46:34.7763407Z  None          
     PQ Customer RFM.PQ Customer RFM           ExecuteSql 2026-11-24T01:46:34.7938565Z  None          
                                                 Rollback 2026-11-24T01:53:26.4049034Z  None          
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         32.7    10.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         32.3    10.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         32.1    10.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData          4.9     5.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq          4.8     4.8       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          0.7     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          0.5     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba     CompressSegment          0.4     0.8       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18          ExecuteSql          0.4     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba          ExecuteSql          0.4     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh          0.3     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be            ReadData          0.3     0.2  100450
```

**Screenshot: the refresh error of v19a-rfm-only on F64 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-24T01:44:58Z run 20261124T014242Z-v19a-5ac6: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-24T01:45:31Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-24T01:45:34Z F64: v19a-rfm-only is b14b149e-b062-4128-955f-42f5effa6126, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T01:45:58Z F64: model size in memory before the refresh: 0.0 MB
2026-11-24T01:45:58Z F64: refresh started, request 91cfe0c0-d465-4cc7-a54b-c153e00391a8
2026-11-24T01:53:40Z F64: refresh failed (Failed) M evaluation memory limit
2026-11-24T01:53:40Z F64: monitoring database Monitoring KQL database
2026-11-24T01:54:30Z F64: ExecutionMetrics event found
```
