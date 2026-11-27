# Harness run 20261125T022015Z-v21-c166

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: b597dec1-4f65-4111-9898-201bc32b6349
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,469 MB, Power Query 3,285 MB, duration 1 min, CPU 192 s, rows 3,032,622, model 85 MB (Backup step in XMLA trace)
- Refresh request 0a5299cb-2618-4794-8693-56a37db03f41, 2026-11-25T02:23:51.053 to 2026-11-25T02:25:25.063, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v21-pq-group-by on PPU data-1m-v1: refreshed, peak 3,426 MB (2026-11-24T19:36:28Z).
  - Peak change: +43 MB (+1.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 3,469 MB vs 604 MB (+2,865 MB), Power Query 3,285 MB vs 529 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 102,281 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (118%); F16 5,001 MB: fits (69%); F32 10,121 MB: fits (34%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (118%); F2-sql 2,947 MB: OVER (118%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  b551b92f-7694-4efc-9e6f-4c13eaec6dcf TabularSequencePoint         83.5     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh         81.4     2.2       0
                         Customer Stats.Customer Stats           ExecuteSql         68.3     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         64.1    18.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         61.1    18.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         60.7    18.3 2349091
                         Customer Stats.Customer Stats              Process         13.0     2.2       0
                         Customer Stats.Customer Stats             ReadData         12.4     1.8  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.8    12.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.6    10.5       0
                                                  <NA>               Commit          6.5     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.8     1.9       0
```

## Log

```
2026-11-25T02:23:07Z run 20261125T022015Z-v21-c166: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T02:23:14Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T02:23:16Z PPU: v21-pq-group-by is b551b92f-7694-4efc-9e6f-4c13eaec6dcf, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T02:23:47Z PPU: model size in memory before the refresh: 118.6 MB
2026-11-25T02:23:50Z PPU: trace started (full)
2026-11-25T02:23:51Z PPU: refresh started, request 0a5299cb-2618-4794-8693-56a37db03f41
2026-11-25T02:25:31Z PPU: refresh refreshed (Completed) 
2026-11-25T02:26:02Z PPU: trace captured 272 events: ProgressReportEnd 254, CommandEnd 10, ExecutionMetrics 8
2026-11-25T02:26:03Z PPU: model size in memory right after the refresh: 118.6 MB
```
