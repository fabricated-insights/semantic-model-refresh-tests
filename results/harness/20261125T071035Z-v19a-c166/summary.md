# Harness run 20261125T071035Z-v19a-c166

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 6f8505ae-0cc2-431c-8479-da1caa486fb8
- Refresh parallelism requested: 6

## PPU

- Result: **failed** (M evaluation memory limit)
- Peak 3,513 MB, Power Query 3,397 MB, duration 19 min, CPU 1,151 s, rows 2,561,140, model n/a (no size)
- Refresh request a2f2ec5b-7a81-4b95-8dce-0685c7398d20, 2026-11-25T07:14:13.073 to 2026-11-25T07:32:54.75, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19a-rfm-only on PPU data-1m-v1: failed, peak 3,523 MB (2026-11-25T01:23:47Z).
  - Peak change: -10 MB (-0.3%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 3,513 MB vs 604 MB (+2,909 MB), Power Query 3,397 MB vs 529 MB, model n/a vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (115%); F16 5,120 MB: fits (69%); F32 10,240 MB: fits (34%); F64 25,600 MB: fits (14%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (115%); F2-sql 3,066 MB: OVER (115%); F64-NE 25,600 MB: fits (14%); F64-NE-csv 25,600 MB: fits (14%); F64-NE-api 25,600 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 17356.
Used features: Odbc.DataSource/Microsoft Spark ODBC Driver/2.8.2.1014/Spark SQL/3.5.0.;Container exited unexpectedly with code 0x0000DEAD. PID: 17356.
Used features: Odbc.DataSource/Microsoft Spark ODBC Driver/2.8.2.1014/Spark SQL/3.5.0.
Container exited unexpectedly with code 0x0000DEAD. PID: 17356.
Used features: Odbc.DataSource/Microsoft Spark ODBC Driver/2.8.2.1014/Spark SQL/3.5.0.
Container exited unexpectedly with code 0x0000DEAD. PID: 17356..
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec    Rows
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      TabularRefresh         98.5    27.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             Process         94.4    27.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            ReadData         93.5    27.5 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba   AnalyzeEncodeData         14.2    15.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba            VertiPaq         13.9    13.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh          8.7     3.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          5.2     1.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          5.0     3.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          4.9     2.9  104990
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba          ExecuteSql          4.0     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          3.6     0.0       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc      TabularRefresh          3.5     0.1       0
```

**Screenshot: the refresh error of v19a-rfm-only on PPU in the service (semantic model > Refresh history > error details), saved as docs/screenshots/ppu-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-25T07:13:21Z run 20261125T071035Z-v19a-c166: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T07:13:34Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T07:13:36Z PPU: v19a-rfm-only is 0838e63d-4a32-4bf9-baff-40e855072adb, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T07:14:09Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-25T07:14:12Z PPU: trace started (full)
2026-11-25T07:14:13Z PPU: refresh started, request a2f2ec5b-7a81-4b95-8dce-0685c7398d20
2026-11-25T07:32:56Z PPU: refresh failed (Failed) M evaluation memory limit
2026-11-25T07:33:27Z PPU: trace captured 253 events: ProgressReportEnd 231, ExecutionMetrics 9, CommandEnd 8, Error 5
```
