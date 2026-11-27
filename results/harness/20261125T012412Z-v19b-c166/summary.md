# Harness run 20261125T012412Z-v19b-c166

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: a0cf223d-3628-4217-81fd-fbf237a68ad4
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 508 MB, Power Query 330 MB, duration 2 min, CPU 153 s, rows 2,561,255, model 73 MB (Backup step in XMLA trace)
- Refresh request 2bf51b6c-3337-4f93-807b-65a3a8bb0ecb, 2026-11-25T01:27:16.073 to 2026-11-25T01:29:29.94, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v19b-rfm-only-1m on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 102,400 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: fits (17%); F16 5,120 MB: fits (10%); F32 10,240 MB: fits (5%); F64 25,600 MB: fits (2%); PPU 102,400 MB: fits (0%); F2-csv 3,066 MB: fits (17%); F2-sql 3,066 MB: fits (17%); F64-NE 25,600 MB: fits (2%); F64-NE-csv 25,600 MB: fits (2%); F64-NE-api 25,600 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  7edf91f5-e219-4d7b-81f7-c11aa530b720 TabularSequencePoint        125.1     0.1       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         65.8     0.0       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         65.8     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         50.5    17.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         50.1    17.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         49.7    17.5 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.9     9.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          8.7     8.7       0
                                                  <NA>               Commit          4.2     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.7     1.6       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          2.6     0.0       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc           ExecuteSql          2.5     0.0       0
```

## Log

```
2026-11-25T01:26:30Z run 20261125T012412Z-v19b-c166: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T01:26:41Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T01:26:44Z PPU: v19b-rfm-only-1m is 7edf91f5-e219-4d7b-81f7-c11aa530b720, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T01:27:12Z PPU: model size in memory before the refresh: 0.0 MB
2026-11-25T01:27:16Z PPU: trace started (full)
2026-11-25T01:27:16Z PPU: refresh started, request 2bf51b6c-3337-4f93-807b-65a3a8bb0ecb
2026-11-25T01:29:56Z PPU: refresh refreshed (Completed) 
2026-11-25T01:30:27Z PPU: trace captured 291 events: ProgressReportEnd 257, ExecutionMetrics 23, CommandEnd 11
2026-11-25T01:30:28Z PPU: model size in memory right after the refresh: 93.7 MB
```
