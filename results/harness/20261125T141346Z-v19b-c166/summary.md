# Harness run 20261125T141346Z-v19b-c166

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 9e2d96b4-2f59-445d-89ba-9ea09567309c
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 936 MB, Power Query 858 MB, duration 1 min, CPU 200 s, rows 2,561,255, model 73 MB (Backup step in XMLA trace)
- Refresh request f9372760-ef4f-440a-b60e-6fc4348e6d16, 2026-11-25T14:15:04.253 to 2026-11-25T14:16:35.73, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19b-rfm-only-1m on PPU data-1m-v1: refreshed, peak 1,029 MB (2026-11-25T07:52:17Z).
  - Peak change: -93 MB (-9.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 936 MB vs 604 MB (+332 MB), Power Query 858 MB vs 529 MB, model 73 MB vs 73 MB.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 102,306 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (31%); F16 5,026 MB: fits (19%); F32 10,146 MB: fits (9%); F64 25,506 MB: fits (4%); PPU 102,306 MB: fits (1%); F2-csv 2,972 MB: fits (31%); F2-sql 2,972 MB: fits (31%); F64-NE 25,506 MB: fits (4%); F64-NE-csv 25,506 MB: fits (4%); F64-NE-api 25,506 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  7edf91f5-e219-4d7b-81f7-c11aa530b720 TabularSequencePoint         83.1     0.1       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         82.8     0.0       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         82.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         70.0    22.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         68.7    22.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         67.6    22.3 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         12.5    13.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         12.1    11.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.1     2.5       0
                                                  <NA>               Commit          5.4     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          5.4     2.5       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          5.2     2.4  104990
```

## Log

```
2026-11-25T14:14:28Z run 20261125T141346Z-v19b-c166: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T14:14:34Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T14:14:36Z PPU: v19b-rfm-only-1m is 7edf91f5-e219-4d7b-81f7-c11aa530b720, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T14:15:00Z PPU: model size in memory before the refresh: 93.7 MB
2026-11-25T14:15:04Z PPU: trace started (full)
2026-11-25T14:15:04Z PPU: refresh started, request f9372760-ef4f-440a-b60e-6fc4348e6d16
2026-11-25T14:16:46Z PPU: refresh refreshed (Completed) 
2026-11-25T14:17:17Z PPU: trace captured 274 events: ProgressReportEnd 256, CommandEnd 10, ExecutionMetrics 8
2026-11-25T14:17:18Z PPU: model size in memory right after the refresh: 93.7 MB
```
