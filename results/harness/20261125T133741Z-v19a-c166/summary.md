# Harness run 20261125T133741Z-v19a-c166

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 682445c5-e2f9-4fca-8a88-3fc2d1d43e75
- Refresh parallelism requested: 6

## PPU

- Result: **failed** (M evaluation memory limit)
- Peak 3,749 MB, Power Query 3,633 MB, duration 20 min, CPU 1,281 s, rows 2,561,140, model n/a (no size)
- Refresh request b37024d2-0696-4c75-9f8f-61151ae608da, 2026-11-25T13:40:43.467 to 2026-11-25T14:00:42.097, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19a-rfm-only on PPU data-1m-v1: failed, peak 3,513 MB (2026-11-25T07:33:27Z).
  - Peak change: +236 MB (+6.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 3,749 MB vs 604 MB (+3,145 MB), Power Query 3,633 MB vs 529 MB, model n/a vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (122%); F16 5,120 MB: fits (73%); F32 10,240 MB: fits (37%); F64 25,600 MB: fits (15%); PPU 102,400 MB: fits (4%); F2-csv 3,066 MB: OVER (122%); F2-sql 3,066 MB: OVER (122%); F64-NE 25,600 MB: fits (15%); F64-NE-csv 25,600 MB: fits (15%); F64-NE-api 25,600 MB: fits (15%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 20764.
Used features: (none).;Container exited unexpectedly with code 0x0000DEAD. PID: 20764.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 20764.
Used features: (none).
Container exited unexpectedly with code 0x0000DEAD. PID: 20764..
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         73.1    18.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         70.3    18.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         69.0    18.5 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData         11.7    13.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq         11.5    11.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh          5.0     2.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          4.1     2.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          4.0     2.1  104990
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba          ExecuteSql          2.7     0.0       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18      TabularRefresh          2.4     0.1       0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18          ExecuteSql          2.2     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          1.8     0.7       0
```

**Screenshot: the refresh error of v19a-rfm-only on PPU in the service (semantic model > Refresh history > error details), saved as docs/screenshots/ppu-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-25T13:39:57Z run 20261125T133741Z-v19a-c166: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T13:40:09Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T13:40:10Z PPU: v19a-rfm-only is 0838e63d-4a32-4bf9-baff-40e855072adb, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T13:40:39Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-25T13:40:43Z PPU: trace started (full)
2026-11-25T13:40:43Z PPU: refresh started, request b37024d2-0696-4c75-9f8f-61151ae608da
2026-11-25T14:00:59Z PPU: refresh failed (Failed) M evaluation memory limit
2026-11-25T14:01:30Z PPU: trace captured 254 events: ProgressReportEnd 231, ExecutionMetrics 10, CommandEnd 8, Error 5
```
