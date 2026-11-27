# Harness run 20261125T055246Z-v19a-c166

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: ce0f011b-8402-489e-a160-b0888af4710c
- Refresh parallelism requested: 1

## PPU

- Result: **failed** (M evaluation memory limit)
- Peak 3,461 MB, Power Query 3,454 MB, duration 40 min, CPU 2,793 s, rows 104,468, model n/a (no size)
- Refresh request 248771ca-9dc3-4c8c-bba8-303625e6abb4, 2026-11-25T05:55:46.74 to 2026-11-25T06:35:44.89, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19a-rfm-only on PPU data-1m-v1: failed, peak 3,321 MB (2026-11-25T00:12:48Z).
  - Peak change: +140 MB (+4.2%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (113%); F16 5,120 MB: fits (68%); F32 10,240 MB: fits (34%); F64 25,600 MB: fits (14%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (113%); F2-sql 3,066 MB: OVER (113%); F64-NE 25,600 MB: fits (14%); F64-NE-csv 25,600 MB: fits (14%); F64-NE-api 25,600 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 29848.
Used features: (none).;Container exited unexpectedly with code 0x0000DEAD. PID: 29848.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 29848.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 29848..
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec   Rows
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          4.2     0.6      0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be          ExecuteSql          3.0     0.0      0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh          2.1     0.1      0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b          ExecuteSql          1.8     0.0      0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be             Process          1.0     0.6      0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be            ReadData          1.0     0.6 100450
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b             Process          0.3     0.1      0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b            ReadData          0.3     0.1   4018
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be   AnalyzeEncodeData          0.0     0.0      0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be     CompressSegment          0.0     0.0      0
                                                                    <NA>            Rollback          0.0     0.0   <NA>
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b     CompressSegment          0.0     0.0      0
```

**Screenshot: the refresh error of v19a-rfm-only on PPU in the service (semantic model > Refresh history > error details), saved as docs/screenshots/ppu-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-25T05:55:02Z run 20261125T055246Z-v19a-c166: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T05:55:12Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T05:55:15Z PPU: v19a-rfm-only is 0838e63d-4a32-4bf9-baff-40e855072adb, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T05:55:43Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-25T05:55:46Z PPU: trace started (full)
2026-11-25T05:55:46Z PPU: refresh started, request 248771ca-9dc3-4c8c-bba8-303625e6abb4
2026-11-25T06:36:04Z PPU: refresh failed (Failed) M evaluation memory limit
2026-11-25T06:36:35Z PPU: trace captured 72 events: ProgressReportEnd 36, ExecutionMetrics 23, CommandEnd 8, Error 5
```
