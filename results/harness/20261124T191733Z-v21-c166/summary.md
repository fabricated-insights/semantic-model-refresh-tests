# Harness run 20261124T191733Z-v21-c166

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: f2814c20-7d7d-4c8e-8976-fe086426f564
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 3,413 MB, Power Query 3,256 MB, duration 2 min, CPU 178 s, rows 3,032,622, model 85 MB (Backup step in XMLA trace)
- Refresh request 1b5472e5-7652-4844-ae02-d5cf44cec00e, 2026-11-24T19:21:13.593 to 2026-11-24T19:23:47.303, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v21-pq-group-by on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 102,308 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (115%); F16 5,028 MB: fits (68%); F32 10,148 MB: fits (34%); F64 25,508 MB: fits (13%); PPU 102,308 MB: fits (3%); F2-csv 2,974 MB: OVER (115%); F2-sql 2,974 MB: OVER (115%); F64-NE 25,508 MB: fits (13%); F64-NE-csv 25,508 MB: fits (13%); F64-NE-api 25,508 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  b551b92f-7694-4efc-9e6f-4c13eaec6dcf TabularSequencePoint        143.7     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh         77.1     2.2       0
                         Customer Stats.Customer Stats           ExecuteSql         67.0     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         56.9    20.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         55.9    20.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         55.5    19.9 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.1    11.3       0
                         Customer Stats.Customer Stats              Process         10.1     2.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.9     9.9       0
                         Customer Stats.Customer Stats             ReadData          9.6     1.8  471482
                                                  <NA>               Commit          6.0     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.7     1.6       0
```

## Log

```
2026-11-24T19:20:29Z run 20261124T191733Z-v21-c166: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T19:20:36Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T19:20:40Z PPU: v21-pq-group-by is b551b92f-7694-4efc-9e6f-4c13eaec6dcf, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T19:21:10Z PPU: model size in memory before the refresh: 92.1 MB
2026-11-24T19:21:13Z PPU: trace started (full)
2026-11-24T19:21:13Z PPU: refresh started, request 1b5472e5-7652-4844-ae02-d5cf44cec00e
2026-11-24T19:23:54Z PPU: refresh refreshed (Completed) 
2026-11-24T19:24:25Z PPU: trace captured 300 events: ProgressReportEnd 255, ExecutionMetrics 34, CommandEnd 11
2026-11-24T19:24:26Z PPU: model size in memory right after the refresh: 118.6 MB
```
