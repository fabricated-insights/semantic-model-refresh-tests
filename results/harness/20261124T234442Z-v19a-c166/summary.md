# Harness run 20261124T234442Z-v19a-c166

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 2660a62f-c33c-4004-b315-1a439d808df5
- Refresh parallelism requested: 1

## PPU

- Result: **failed** (M evaluation memory limit)
- Peak 3,321 MB, Power Query 3,317 MB, duration 24 min, CPU 1,415 s, rows 4,018, model 0 MB (Backup step in XMLA trace)
- Refresh request 1639b1b3-9eeb-4a7c-8a48-3d994f90e6e2, 2026-11-24T23:48:03.923 to 2026-11-25T00:12:10.443, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v19a-rfm-only on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (108%); F16 5,120 MB: fits (65%); F32 10,240 MB: fits (32%); F64 25,600 MB: fits (13%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (108%); F2-sql 3,066 MB: OVER (108%); F64-NE 25,600 MB: fits (13%); F64-NE-csv 25,600 MB: fits (13%); F64-NE-api 25,600 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 21428.
Used features: (none).;Container exited unexpectedly with code 0x0000DEAD. PID: 21428.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 21428.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 21428..
```

Slowest steps:

```
                                        Object           OperationDetailName  DurationSec  CpuSec   Rows
Date.Date-44d762f0-a871-4687-b253-096276d9658b                TabularRefresh          2.7     0.1      0
Date.Date-44d762f0-a871-4687-b253-096276d9658b                    ExecuteSql          2.4     0.0      0
                                          <NA>                        Commit          0.9     0.0   <NA>
          0838e63d-4a32-4bf9-baff-40e855072adb                        Backup          0.5     0.1 428082
Date.Date-44d762f0-a871-4687-b253-096276d9658b                       Process          0.2     0.1      0
Date.Date-44d762f0-a871-4687-b253-096276d9658b                      ReadData          0.1     0.1   4018
          0838e63d-4a32-4bf9-baff-40e855072adb          TabularSequencePoint          0.0     0.0      0
          0838e63d-4a32-4bf9-baff-40e855072adb MetadataTraversalDuringBackup          0.0     0.0      0
          0838e63d-4a32-4bf9-baff-40e855072adb                 TabularCommit          0.0     0.0      0
Date.Date-44d762f0-a871-4687-b253-096276d9658b               CompressSegment          0.0     0.0      0
Date.Date-44d762f0-a871-4687-b253-096276d9658b             AnalyzeEncodeData          0.0     0.0      0
                                          <NA>                      Rollback          0.0     0.0   <NA>
```

**Screenshot: the refresh error of v19a-rfm-only on PPU in the service (semantic model > Refresh history > error details), saved as docs/screenshots/ppu-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-24T23:47:17Z run 20261124T234442Z-v19a-c166: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T23:47:27Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T23:47:30Z PPU: v19a-rfm-only is 0838e63d-4a32-4bf9-baff-40e855072adb, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T23:48:00Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-24T23:48:03Z PPU: trace started (full)
2026-11-24T23:48:04Z PPU: refresh started, request 1639b1b3-9eeb-4a7c-8a48-3d994f90e6e2
2026-11-25T00:12:18Z PPU: refresh failed (Failed) M evaluation memory limit
2026-11-25T00:12:48Z PPU: trace captured 76 events: ProgressReportEnd 32, ExecutionMetrics 28, CommandEnd 11, Error 5
```
