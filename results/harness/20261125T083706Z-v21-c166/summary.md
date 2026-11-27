# Harness run 20261125T083706Z-v21-c166

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: ca1ac912-b2ef-431d-8850-566dd099a7b3
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 3,540 MB, Power Query 3,363 MB, duration 2 min, CPU 235 s, rows 3,032,622, model 85 MB (Backup step in XMLA trace)
- Refresh request 5359c0e1-98d9-4370-a43c-eadc6d05871c, 2026-11-25T08:38:49.527 to 2026-11-25T08:40:53.953, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v21-pq-group-by on PPU data-1m-v1: refreshed, peak 3,519 MB (2026-11-25T02:19:39Z).
  - Peak change: +21 MB (+0.6%).
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 102,281 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (120%); F16 5,001 MB: fits (71%); F32 10,121 MB: fits (35%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (120%); F2-sql 2,947 MB: OVER (120%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  b551b92f-7694-4efc-9e6f-4c13eaec6dcf TabularSequencePoint        114.8     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        103.2     2.1       0
                         Customer Stats.Customer Stats           ExecuteSql         83.1     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         75.1    23.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         73.8    23.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         73.5    22.9 2349091
                         Customer Stats.Customer Stats              Process         20.1     2.1       0
                         Customer Stats.Customer Stats             ReadData         19.6     1.8  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.7    11.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.5    10.4       0
                                                  <NA>               Commit          6.2     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.1     2.9       0
```

## Log

```
2026-11-25T08:38:12Z run 20261125T083706Z-v21-c166: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T08:38:20Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T08:38:21Z PPU: v21-pq-group-by is b551b92f-7694-4efc-9e6f-4c13eaec6dcf, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T08:38:45Z PPU: model size in memory before the refresh: 118.6 MB
2026-11-25T08:38:49Z PPU: trace started (full)
2026-11-25T08:38:49Z PPU: refresh started, request 5359c0e1-98d9-4370-a43c-eadc6d05871c
2026-11-25T08:41:00Z PPU: refresh refreshed (Completed) 
2026-11-25T08:41:31Z PPU: trace captured 272 events: ProgressReportEnd 254, CommandEnd 10, ExecutionMetrics 8
2026-11-25T08:41:32Z PPU: model size in memory right after the refresh: 118.6 MB
```
