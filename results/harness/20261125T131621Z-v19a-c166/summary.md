# Harness run 20261125T131621Z-v19a-c166

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: ef74b3ab-ccf7-4df4-86b4-5259984f7075
- Refresh parallelism requested: 2

## PPU

- Result: **failed** (M evaluation memory limit)
- Peak 3,605 MB, Power Query 3,489 MB, duration 16 min, CPU 1,043 s, rows 2,561,140, model n/a (no size)
- Refresh request d8843d0b-192d-43c1-81a5-1bbefaf8f6df, 2026-11-25T13:19:48.497 to 2026-11-25T13:36:16.027, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19a-rfm-only on PPU data-1m-v1: failed, peak 3,512 MB (2026-11-25T07:10:04Z).
  - Peak change: +93 MB (+2.6%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (118%); F16 5,120 MB: fits (70%); F32 10,240 MB: fits (35%); F64 25,600 MB: fits (14%); PPU 102,400 MB: fits (4%); F2-csv 3,066 MB: OVER (118%); F2-sql 3,066 MB: OVER (118%); F64-NE 25,600 MB: fits (14%); F64-NE-csv 25,600 MB: fits (14%); F64-NE-api 25,600 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 27864.
Used features: (none).;Container exited unexpectedly with code 0x0000DEAD. PID: 27864.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 27864.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 27864..
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         73.4    20.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         72.8    20.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         72.4    20.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData         13.0    12.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq         12.8    11.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh          3.7     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          2.8     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          2.7     1.7  104990
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba     CompressSegment          1.4     1.9       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          1.2     0.7       0
                                                           Customer.Name      TabularRefresh          0.9     0.0       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          0.9     0.0       0
```

**Screenshot: the refresh error of v19a-rfm-only on PPU in the service (semantic model > Refresh history > error details), saved as docs/screenshots/ppu-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-25T13:19:00Z run 20261125T131621Z-v19a-c166: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T13:19:12Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T13:19:14Z PPU: v19a-rfm-only is 0838e63d-4a32-4bf9-baff-40e855072adb, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T13:19:44Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-25T13:19:48Z PPU: trace started (full)
2026-11-25T13:19:48Z PPU: refresh started, request d8843d0b-192d-43c1-81a5-1bbefaf8f6df
2026-11-25T13:36:32Z PPU: refresh failed (Failed) M evaluation memory limit
2026-11-25T13:37:03Z PPU: trace captured 253 events: ProgressReportEnd 231, ExecutionMetrics 9, CommandEnd 8, Error 5
```
