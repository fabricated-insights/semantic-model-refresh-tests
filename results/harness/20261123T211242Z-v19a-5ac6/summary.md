# Harness run 20261123T211242Z-v19a-5ac6

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 88161908-dc2d-4adf-812b-2b6608a51986
- Refresh parallelism requested: 1

## F64

- Result: **failed** (M evaluation memory limit)
- Peak 3,318 MB, Power Query 3,315 MB, duration 7 min, CPU 423 s, rows n/a, model n/a (no size)
- Refresh request 37f008e2-dd54-4ef7-ba88-57cced4c91e7, 2026-11-23T21:13:51.23 to 2026-11-23T21:21:12.607, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v19a-rfm-only on F64 data-1m-v1: failed, peak 3,426 MB (2026-11-23T17:04:55Z).
  - Peak change: -108 MB (-3.2%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (108%); F16 5,120 MB: fits (65%); F32 10,240 MB: fits (32%); F64 25,600 MB: fits (13%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (108%); F2-sql 3,066 MB: OVER (108%); F64-NE 25,600 MB: fits (13%); F64-NE-csv 25,600 MB: fits (13%); F64-NE-api 25,600 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 25476.
Used features: Odbc.DataSource/Microsoft ODBC Driver for Google BigQuery/2.6.1.1003/BigQuery/2.;Container exited unexpectedly with code 0x0000DEAD. PID: 25476.
Used features: Odbc.DataSource/Microsoft ODBC Driver for Google BigQuery/2.6.1.1003/BigQuery/2.
Container exited unexpectedly with code 0x0000DEAD. PID: 25476.
Used features: Odbc.DataSource/Microsoft ODBC Driver for Google BigQuery/2.6.1.1003/BigQuery/2.
Container exited unexpectedly with code 0x0000DEAD. PID: 25476..
```

Steps running or failed when it stopped:

```
                              Object  OperationDetailName                        Began Ended EndStatus
b14b149e-b062-4128-955f-42f5effa6126 TabularSequencePoint 2026-11-23T21:13:52.9356847Z  None          
     PQ Customer RFM.PQ Customer RFM       TabularRefresh 2026-11-23T21:13:52.9691448Z  None          
     PQ Customer RFM.PQ Customer RFM           ExecuteSql 2026-11-23T21:13:53.1118654Z  None          
```

Slowest steps:

```
Object OperationDetailName  DurationSec  CpuSec  Rows
                  Rollback          0.0     0.0     0
```

**Screenshot: the refresh error of v19a-rfm-only on F64 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-23T21:13:18Z run 20261123T211242Z-v19a-5ac6: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T21:13:28Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T21:13:31Z F64: v19a-rfm-only is b14b149e-b062-4128-955f-42f5effa6126, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T21:13:51Z F64: model size in memory before the refresh: 0.0 MB
2026-11-23T21:13:51Z F64: refresh started, request 37f008e2-dd54-4ef7-ba88-57cced4c91e7
2026-11-23T21:21:32Z F64: refresh failed (Failed) M evaluation memory limit
2026-11-23T21:21:33Z F64: monitoring database Monitoring KQL database
2026-11-23T21:23:08Z F64: ExecutionMetrics event found
```
