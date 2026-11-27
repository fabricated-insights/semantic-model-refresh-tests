# Harness run 20261125T140728Z-v19b-c166

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 85dc964b-448b-4cdb-a7f4-9e1b178d707f
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 1,033 MB, Power Query 888 MB, duration 2 min, CPU 209 s, rows 2,561,255, model 73 MB (Backup step in XMLA trace)
- Refresh request 7cc6c7b0-b9f6-48d0-9747-bf0d7eaa3267, 2026-11-25T14:10:35.52 to 2026-11-25T14:12:17.203, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19b-rfm-only-1m on PPU data-1m-v1: refreshed, peak 886 MB (2026-11-25T07:45:57Z).
  - Peak change: +147 MB (+16.6%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 102,306 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (35%); F16 5,026 MB: fits (21%); F32 10,146 MB: fits (10%); F64 25,506 MB: fits (4%); PPU 102,306 MB: fits (1%); F2-csv 2,972 MB: fits (35%); F2-sql 2,972 MB: fits (35%); F64-NE 25,506 MB: fits (4%); F64-NE-csv 25,506 MB: fits (4%); F64-NE-api 25,506 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  7edf91f5-e219-4d7b-81f7-c11aa530b720 TabularSequencePoint         93.4     0.1       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         90.6     0.0       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         90.5     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         86.1    23.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         85.1    23.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         84.5    23.7 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.1    11.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.7    10.6       0
                                                  <NA>               Commit          5.3     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.3     2.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.0     2.5       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          3.8     2.5  104990
```

## Log

```
2026-11-25T14:09:48Z run 20261125T140728Z-v19b-c166: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T14:09:56Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T14:09:57Z PPU: v19b-rfm-only-1m is 7edf91f5-e219-4d7b-81f7-c11aa530b720, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T14:10:31Z PPU: model size in memory before the refresh: 93.7 MB
2026-11-25T14:10:35Z PPU: trace started (full)
2026-11-25T14:10:35Z PPU: refresh started, request 7cc6c7b0-b9f6-48d0-9747-bf0d7eaa3267
2026-11-25T14:12:46Z PPU: refresh refreshed (Completed) 
2026-11-25T14:13:17Z PPU: trace captured 274 events: ProgressReportEnd 256, CommandEnd 10, ExecutionMetrics 8
2026-11-25T14:13:18Z PPU: model size in memory right after the refresh: 93.7 MB
```
