# Harness run 20261125T004249Z-v19a-c166

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 1bc21871-cddb-4776-843d-5ba5b9d6302b
- Refresh parallelism requested: 6

## PPU

- Result: **failed** (M evaluation memory limit)
- Peak 3,523 MB, Power Query 3,407 MB, duration 37 min, CPU 2,574 s, rows 2,561,140, model n/a (no size)
- Refresh request affb67cc-fecd-4e69-8345-bbbe81d7fd88, 2026-11-25T00:46:00.547 to 2026-11-25T01:22:52.443, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v19a-rfm-only on PPU data-1m-v1.
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 3,523 MB vs 604 MB (+2,919 MB), Power Query 3,407 MB vs 529 MB, model n/a vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (115%); F16 5,120 MB: fits (69%); F32 10,240 MB: fits (34%); F64 25,600 MB: fits (14%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (115%); F2-sql 3,066 MB: OVER (115%); F64-NE 25,600 MB: fits (14%); F64-NE-csv 25,600 MB: fits (14%); F64-NE-api 25,600 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 35616.
Used features: (none).;Container exited unexpectedly with code 0x0000DEAD. PID: 35616.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 35616.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 35616..
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         68.1    22.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         65.4    21.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         64.5    21.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData         11.8    13.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq         11.6    11.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh          3.8     2.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          3.5     0.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          3.3     2.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          3.1     1.9  104990
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh          2.7     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          2.6     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba          ExecuteSql          2.6     0.0       0
```

**Screenshot: the refresh error of v19a-rfm-only on PPU in the service (semantic model > Refresh history > error details), saved as docs/screenshots/ppu-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-25T00:45:12Z run 20261125T004249Z-v19a-c166: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T00:45:24Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T00:45:26Z PPU: v19a-rfm-only is 0838e63d-4a32-4bf9-baff-40e855072adb, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T00:45:56Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-25T00:46:00Z PPU: trace started (full)
2026-11-25T00:46:00Z PPU: refresh started, request affb67cc-fecd-4e69-8345-bbbe81d7fd88
2026-11-25T01:23:17Z PPU: refresh failed (Failed) M evaluation memory limit
2026-11-25T01:23:47Z PPU: trace captured 254 events: ProgressReportEnd 231, ExecutionMetrics 10, CommandEnd 8, Error 5
```
