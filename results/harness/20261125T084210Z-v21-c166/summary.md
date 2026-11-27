# Harness run 20261125T084210Z-v21-c166

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: dd59e11d-4b43-4bdf-8003-d31ce2b86949
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,518 MB, Power Query 3,341 MB, duration 2 min, CPU 254 s, rows 3,032,622, model 85 MB (Backup step in XMLA trace)
- Refresh request 63f2af8c-bb56-4f97-bb1f-28dc08b705ea, 2026-11-25T08:45:19.833 to 2026-11-25T08:47:35.363, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v21-pq-group-by on PPU data-1m-v1: refreshed, peak 3,469 MB (2026-11-25T02:26:02Z).
  - Peak change: +49 MB (+1.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 3,518 MB vs 604 MB (+2,914 MB), Power Query 3,341 MB vs 529 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 102,281 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (119%); F16 5,001 MB: fits (70%); F32 10,121 MB: fits (35%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (119%); F2-sql 2,947 MB: OVER (119%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  b551b92f-7694-4efc-9e6f-4c13eaec6dcf TabularSequencePoint        125.8     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        123.3     2.7       0
                         Customer Stats.Customer Stats           ExecuteSql        107.8     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         67.5    20.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         65.9    20.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         65.5    20.7 2349091
                         Customer Stats.Customer Stats              Process         15.4     2.7       0
                         Customer Stats.Customer Stats             ReadData         14.8     2.2  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.2    11.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.0    10.0       0
                                                  <NA>               Commit          5.9     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.1     2.2       0
```

## Log

```
2026-11-25T08:44:34Z run 20261125T084210Z-v21-c166: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T08:44:41Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T08:44:43Z PPU: v21-pq-group-by is b551b92f-7694-4efc-9e6f-4c13eaec6dcf, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T08:45:16Z PPU: model size in memory before the refresh: 118.6 MB
2026-11-25T08:45:19Z PPU: trace started (full)
2026-11-25T08:45:20Z PPU: refresh started, request 63f2af8c-bb56-4f97-bb1f-28dc08b705ea
2026-11-25T08:48:00Z PPU: refresh refreshed (Completed) 
2026-11-25T08:48:31Z PPU: trace captured 272 events: ProgressReportEnd 254, CommandEnd 10, ExecutionMetrics 8
2026-11-25T08:48:32Z PPU: model size in memory right after the refresh: 118.6 MB
```
