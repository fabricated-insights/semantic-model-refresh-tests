# Harness run 20261125T001331Z-v19a-c166

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 0047b5b4-3835-47d4-8eb9-abf1edc701e7
- Refresh parallelism requested: 2

## PPU

- Result: **failed** (M evaluation memory limit)
- Peak 3,516 MB, Power Query 3,400 MB, duration 26 min, CPU 1,706 s, rows 2,561,140, model n/a (no size)
- Refresh request f33a13ed-7338-44e4-a1a5-4ec798eb5fed, 2026-11-25T00:15:01.377 to 2026-11-25T00:41:34.563, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v19a-rfm-only on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (115%); F16 5,120 MB: fits (69%); F32 10,240 MB: fits (34%); F64 25,600 MB: fits (14%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (115%); F2-sql 3,066 MB: OVER (115%); F64-NE 25,600 MB: fits (14%); F64-NE-csv 25,600 MB: fits (14%); F64-NE-api 25,600 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 33344.
Used features: (none).;Container exited unexpectedly with code 0x0000DEAD. PID: 33344.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 33344.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 33344..
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         69.5    23.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         68.1    23.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         67.7    22.9 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData         11.3    12.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq         11.1    11.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh          3.4     2.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          2.9     2.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          2.8     2.0  104990
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba          ExecuteSql          1.3     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          1.0     0.7       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh          0.9     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba     CompressSegment          0.8     1.6       0
```

**Screenshot: the refresh error of v19a-rfm-only on PPU in the service (semantic model > Refresh history > error details), saved as docs/screenshots/ppu-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-25T00:14:11Z run 20261125T001331Z-v19a-c166: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T00:14:22Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T00:14:23Z PPU: v19a-rfm-only is 0838e63d-4a32-4bf9-baff-40e855072adb, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T00:14:57Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-25T00:15:01Z PPU: trace started (full)
2026-11-25T00:15:01Z PPU: refresh started, request f33a13ed-7338-44e4-a1a5-4ec798eb5fed
2026-11-25T00:41:46Z PPU: refresh failed (Failed) M evaluation memory limit
2026-11-25T00:42:17Z PPU: trace captured 254 events: ProgressReportEnd 231, ExecutionMetrics 10, CommandEnd 8, Error 5
```
