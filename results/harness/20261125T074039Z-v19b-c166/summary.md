# Harness run 20261125T074039Z-v19b-c166

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 3cbcbaea-0ea3-4f8b-8ec5-25ff03014dec
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 886 MB, Power Query 672 MB, duration 1 min, CPU 182 s, rows 2,561,255, model 73 MB (Backup step in XMLA trace)
- Refresh request c2732083-e60a-4395-b7a9-5edabf27aacf, 2026-11-25T07:43:45.823 to 2026-11-25T07:45:12.127, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19b-rfm-only-1m on PPU data-1m-v1: refreshed, peak 794 MB (2026-11-25T01:36:22Z).
  - Peak change: +92 MB (+11.6%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 102,306 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (30%); F16 5,026 MB: fits (18%); F32 10,146 MB: fits (9%); F64 25,506 MB: fits (3%); PPU 102,306 MB: fits (1%); F2-csv 2,972 MB: fits (30%); F2-sql 2,972 MB: fits (30%); F64-NE 25,506 MB: fits (3%); F64-NE-csv 25,506 MB: fits (3%); F64-NE-api 25,506 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  7edf91f5-e219-4d7b-81f7-c11aa530b720 TabularSequencePoint         78.5     0.1       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         76.9     0.1       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         76.8     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         66.3    18.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         65.5    18.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         65.2    18.3 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.4    11.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.2    10.2       0
                                                  <NA>               Commit          5.1     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.0     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.6     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.5     1.6  104990
```

## Log

```
2026-11-25T07:43:03Z run 20261125T074039Z-v19b-c166: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T07:43:12Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T07:43:14Z PPU: v19b-rfm-only-1m is 7edf91f5-e219-4d7b-81f7-c11aa530b720, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T07:43:42Z PPU: model size in memory before the refresh: 93.7 MB
2026-11-25T07:43:45Z PPU: trace started (full)
2026-11-25T07:43:45Z PPU: refresh started, request c2732083-e60a-4395-b7a9-5edabf27aacf
2026-11-25T07:45:26Z PPU: refresh refreshed (Completed) 
2026-11-25T07:45:57Z PPU: trace captured 274 events: ProgressReportEnd 256, CommandEnd 10, ExecutionMetrics 8
2026-11-25T07:45:57Z PPU: model size in memory right after the refresh: 93.7 MB
```
