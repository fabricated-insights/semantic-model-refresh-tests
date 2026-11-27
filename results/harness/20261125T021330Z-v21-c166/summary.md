# Harness run 20261125T021330Z-v21-c166

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: c4c2d1f3-7af7-401c-9d46-91abb346ca76
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 3,519 MB, Power Query 3,342 MB, duration 2 min, CPU 247 s, rows 3,032,622, model 85 MB (Backup step in XMLA trace)
- Refresh request d5ca6b15-2304-4717-83bd-fa4f006d9a5d, 2026-11-25T02:16:27.78 to 2026-11-25T02:18:40.763, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v21-pq-group-by on PPU data-1m-v1: refreshed, peak 3,455 MB (2026-11-24T19:30:49Z).
  - Peak change: +64 MB (+1.9%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 102,281 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (119%); F16 5,001 MB: fits (70%); F32 10,121 MB: fits (35%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (119%); F2-sql 2,947 MB: OVER (119%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  b551b92f-7694-4efc-9e6f-4c13eaec6dcf TabularSequencePoint        124.5     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        119.7     2.5       0
                         Customer Stats.Customer Stats           ExecuteSql        103.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         63.6    19.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         63.1    19.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         62.6    19.0 2349091
                         Customer Stats.Customer Stats              Process         16.0     2.5       0
                         Customer Stats.Customer Stats             ReadData         15.5     2.1  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.9    12.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.7    10.7       0
                                                  <NA>               Commit          6.4     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.4     1.7       0
```

## Log

```
2026-11-25T02:15:48Z run 20261125T021330Z-v21-c166: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T02:15:56Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T02:15:57Z PPU: v21-pq-group-by is b551b92f-7694-4efc-9e6f-4c13eaec6dcf, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T02:16:24Z PPU: model size in memory before the refresh: 118.6 MB
2026-11-25T02:16:27Z PPU: trace started (full)
2026-11-25T02:16:27Z PPU: refresh started, request d5ca6b15-2304-4717-83bd-fa4f006d9a5d
2026-11-25T02:19:08Z PPU: refresh refreshed (Completed) 
2026-11-25T02:19:39Z PPU: trace captured 272 events: ProgressReportEnd 254, CommandEnd 10, ExecutionMetrics 8
2026-11-25T02:19:40Z PPU: model size in memory right after the refresh: 118.6 MB
```
