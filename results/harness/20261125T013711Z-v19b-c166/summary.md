# Harness run 20261125T013711Z-v19b-c166

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 5a9a987e-5ac6-48da-a9f4-ec2fee308fd3
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 876 MB, Power Query 850 MB, duration 1 min, CPU 203 s, rows 2,561,255, model 73 MB (Backup step in XMLA trace)
- Refresh request caa65a38-3927-4053-acaa-f6de93cdb182, 2026-11-25T01:40:35.75 to 2026-11-25T01:42:12.31, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v19b-rfm-only-1m on PPU data-1m-v1.
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 876 MB vs 604 MB (+272 MB), Power Query 850 MB vs 529 MB, model 73 MB vs 73 MB.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 102,306 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (29%); F16 5,026 MB: fits (17%); F32 10,146 MB: fits (9%); F64 25,506 MB: fits (3%); PPU 102,306 MB: fits (1%); F2-csv 2,972 MB: fits (29%); F2-sql 2,972 MB: fits (29%); F64-NE 25,506 MB: fits (3%); F64-NE-csv 25,506 MB: fits (3%); F64-NE-api 25,506 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  7edf91f5-e219-4d7b-81f7-c11aa530b720 TabularSequencePoint         87.8     0.1       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         87.4     0.0       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         87.4     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         74.8    23.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         73.9    23.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         73.4    23.2 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.1    12.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.9    10.8       0
                                                  <NA>               Commit          6.0     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.5     2.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          5.0     2.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          4.9     1.9  104990
```

## Log

```
2026-11-25T01:39:52Z run 20261125T013711Z-v19b-c166: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T01:40:00Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T01:40:02Z PPU: v19b-rfm-only-1m is 7edf91f5-e219-4d7b-81f7-c11aa530b720, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T01:40:32Z PPU: model size in memory before the refresh: 93.7 MB
2026-11-25T01:40:35Z PPU: trace started (full)
2026-11-25T01:40:35Z PPU: refresh started, request caa65a38-3927-4053-acaa-f6de93cdb182
2026-11-25T01:42:16Z PPU: refresh refreshed (Completed) 
2026-11-25T01:42:46Z PPU: trace captured 285 events: ProgressReportEnd 256, ExecutionMetrics 19, CommandEnd 10
2026-11-25T01:42:47Z PPU: model size in memory right after the refresh: 93.7 MB
```
