# Harness run 20261125T063712Z-v19a-c166

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 3abc8eab-357a-4214-b80c-70b9349bebf3
- Refresh parallelism requested: 2

## PPU

- Result: **failed** (M evaluation memory limit)
- Peak 3,512 MB, Power Query 3,396 MB, duration 29 min, CPU 1,967 s, rows 2,561,140, model n/a (no size)
- Refresh request 461ed135-3615-4290-9e03-ec037ff47106, 2026-11-25T06:40:47.807 to 2026-11-25T07:09:25.157, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19a-rfm-only on PPU data-1m-v1: failed, peak 3,516 MB (2026-11-25T00:42:17Z).
  - Peak change: -4 MB (-0.1%).
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (115%); F16 5,120 MB: fits (69%); F32 10,240 MB: fits (34%); F64 25,600 MB: fits (14%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (115%); F2-sql 3,066 MB: OVER (115%); F64-NE 25,600 MB: fits (14%); F64-NE-csv 25,600 MB: fits (14%); F64-NE-api 25,600 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 3532.
Used features: Odbc.DataSource/SnowflakeODBC_sb64.dll/3.3.3.1010/Snowflake/10.42.104.;Container exited unexpectedly with code 0x0000DEAD. PID: 3532.
Used features: Odbc.DataSource/SnowflakeODBC_sb64.dll/3.3.3.1010/Snowflake/10.42.104.
Container exited unexpectedly with code 0x0000DEAD. PID: 3532.
Used features: Odbc.DataSource/SnowflakeODBC_sb64.dll/3.3.3.1010/Snowflake/10.42.104.
Container exited unexpectedly with code 0x0000DEAD. PID: 3532..
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         72.8    20.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         71.3    20.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         70.7    20.6 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData         12.6    14.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq         12.4    12.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh          3.7     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          3.2     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          3.1     1.7  104990
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba          ExecuteSql          1.4     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba     CompressSegment          1.3     2.4       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          1.0     0.6       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          0.9     0.1       0
```

**Screenshot: the refresh error of v19a-rfm-only on PPU in the service (semantic model > Refresh history > error details), saved as docs/screenshots/ppu-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-25T06:39:56Z run 20261125T063712Z-v19a-c166: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T06:40:09Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T06:40:10Z PPU: v19a-rfm-only is 0838e63d-4a32-4bf9-baff-40e855072adb, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T06:40:44Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-25T06:40:47Z PPU: trace started (full)
2026-11-25T06:40:47Z PPU: refresh started, request 461ed135-3615-4290-9e03-ec037ff47106
2026-11-25T07:09:33Z PPU: refresh failed (Failed) M evaluation memory limit
2026-11-25T07:10:04Z PPU: trace captured 254 events: ProgressReportEnd 231, ExecutionMetrics 10, CommandEnd 8, Error 5
```
