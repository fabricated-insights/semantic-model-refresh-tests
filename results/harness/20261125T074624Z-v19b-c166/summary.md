# Harness run 20261125T074624Z-v19b-c166

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: b3abda61-a459-4f46-a542-35f5f7ff25d5
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,029 MB, Power Query 762 MB, duration 1 min, CPU 165 s, rows 2,561,255, model 73 MB (Backup step in XMLA trace)
- Refresh request 8ca9d054-7c49-4eab-89ee-60dbf099d66e, 2026-11-25T07:50:05.963 to 2026-11-25T07:51:25.657, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19b-rfm-only-1m on PPU data-1m-v1: refreshed, peak 876 MB (2026-11-25T01:42:47Z).
  - Peak change: +153 MB (+17.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 1,029 MB vs 604 MB (+425 MB), Power Query 762 MB vs 529 MB, model 73 MB vs 73 MB.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 102,306 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (35%); F16 5,026 MB: fits (20%); F32 10,146 MB: fits (10%); F64 25,506 MB: fits (4%); PPU 102,306 MB: fits (1%); F2-csv 2,972 MB: fits (35%); F2-sql 2,972 MB: fits (35%); F64-NE 25,506 MB: fits (4%); F64-NE-csv 25,506 MB: fits (4%); F64-NE-api 25,506 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  7edf91f5-e219-4d7b-81f7-c11aa530b720 TabularSequencePoint         72.3     0.1       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         72.0     0.0       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         71.9     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         55.6    16.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         54.9    16.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         54.5    16.7 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.7    10.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.5     9.5       0
                                                  <NA>               Commit          4.8     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.5     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.6     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.5     1.6  104990
```

## Log

```
2026-11-25T07:49:28Z run 20261125T074624Z-v19b-c166: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T07:49:35Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T07:49:36Z PPU: v19b-rfm-only-1m is 7edf91f5-e219-4d7b-81f7-c11aa530b720, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T07:50:02Z PPU: model size in memory before the refresh: 93.7 MB
2026-11-25T07:50:05Z PPU: trace started (full)
2026-11-25T07:50:06Z PPU: refresh started, request 8ca9d054-7c49-4eab-89ee-60dbf099d66e
2026-11-25T07:51:46Z PPU: refresh refreshed (Completed) 
2026-11-25T07:52:17Z PPU: trace captured 274 events: ProgressReportEnd 256, CommandEnd 10, ExecutionMetrics 8
2026-11-25T07:52:18Z PPU: model size in memory right after the refresh: 93.7 MB
```
