# Harness run 20261125T125127Z-v19a-c166

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: b572ce47-ae87-44b0-8ed6-cba1e4ebc194
- Refresh parallelism requested: 1

## PPU

- Result: **failed** (M evaluation memory limit)
- Peak 3,672 MB, Power Query 3,582 MB, duration 21 min, CPU 1,169 s, rows 2,561,140, model n/a (no size)
- Refresh request efb2241d-e477-4011-b984-dca4113243c0, 2026-11-25T12:54:40.573 to 2026-11-25T13:15:23.157, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19a-rfm-only on PPU data-1m-v1: failed, peak 3,461 MB (2026-11-25T06:36:35Z).
  - Peak change: +211 MB (+6.1%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (120%); F16 5,120 MB: fits (72%); F32 10,240 MB: fits (36%); F64 25,600 MB: fits (14%); PPU 102,400 MB: fits (4%); F2-csv 3,066 MB: OVER (120%); F2-sql 3,066 MB: OVER (120%); F64-NE 25,600 MB: fits (14%); F64-NE-csv 25,600 MB: fits (14%); F64-NE-api 25,600 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 22516.
Used features: ADOMD.NET/17.0.102.16.;Container exited unexpectedly with code 0x0000DEAD. PID: 22516.
Used features: ADOMD.NET/17.0.102.16.
Container exited unexpectedly with code 0x0000DEAD. PID: 22516.
Used features: ADOMD.NET/17.0.102.16.
Container exited unexpectedly with code 0x0000DEAD. PID: 22516..
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         80.0    21.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         79.4    21.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         79.0    20.9 2349091
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh         20.5     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql         15.7     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData         12.4    12.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq         12.2    11.4       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          4.6     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          4.5     1.7  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          0.9     0.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba     CompressSegment          0.8     1.5       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be             Process          0.7     0.4       0
```

**Screenshot: the refresh error of v19a-rfm-only on PPU in the service (semantic model > Refresh history > error details), saved as docs/screenshots/ppu-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-25T12:53:45Z run 20261125T125127Z-v19a-c166: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T12:53:56Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T12:53:58Z PPU: v19a-rfm-only is 0838e63d-4a32-4bf9-baff-40e855072adb, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T12:54:36Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-25T12:54:40Z PPU: trace started (full)
2026-11-25T12:54:41Z PPU: refresh started, request efb2241d-e477-4011-b984-dca4113243c0
2026-11-25T13:15:25Z PPU: refresh failed (Failed) M evaluation memory limit
2026-11-25T13:15:56Z PPU: trace captured 169 events: ProgressReportEnd 145, ExecutionMetrics 11, CommandEnd 8, Error 5
```
