# Harness run 20261125T013056Z-v19b-c166

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 7a69cdd3-d3e1-49e8-808a-b876af93b599
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 794 MB, Power Query 564 MB, duration 1 min, CPU 158 s, rows 2,561,255, model 73 MB (Backup step in XMLA trace)
- Refresh request e702f7c1-86e2-45f8-baed-0f05ee215f75, 2026-11-25T01:34:11 to 2026-11-25T01:35:30.82, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v19b-rfm-only-1m on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 102,306 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (27%); F16 5,026 MB: fits (16%); F32 10,146 MB: fits (8%); F64 25,506 MB: fits (3%); PPU 102,306 MB: fits (1%); F2-csv 2,972 MB: fits (27%); F2-sql 2,972 MB: fits (27%); F64-NE 25,506 MB: fits (3%); F64-NE-csv 25,506 MB: fits (3%); F64-NE-api 25,506 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  7edf91f5-e219-4d7b-81f7-c11aa530b720 TabularSequencePoint         72.1     0.1       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         66.7     0.0       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         66.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         53.3    17.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         52.6    17.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         52.3    17.7 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.6    10.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.4     9.4       0
                                                  <NA>               Commit          4.5     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.8     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.5     1.5       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.4     1.5  104990
```

## Log

```
2026-11-25T01:33:27Z run 20261125T013056Z-v19b-c166: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T01:33:35Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T01:33:37Z PPU: v19b-rfm-only-1m is 7edf91f5-e219-4d7b-81f7-c11aa530b720, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T01:34:07Z PPU: model size in memory before the refresh: 93.7 MB
2026-11-25T01:34:10Z PPU: trace started (full)
2026-11-25T01:34:11Z PPU: refresh started, request e702f7c1-86e2-45f8-baed-0f05ee215f75
2026-11-25T01:35:51Z PPU: refresh refreshed (Completed) 
2026-11-25T01:36:22Z PPU: trace captured 274 events: ProgressReportEnd 256, CommandEnd 10, ExecutionMetrics 8
2026-11-25T01:36:23Z PPU: model size in memory right after the refresh: 93.7 MB
```
