# Harness run 20261124T193129Z-v21-c166

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 95f0d107-417c-4d8b-9a75-33818856a1ef
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 3,426 MB, Power Query 3,252 MB, duration 1 min, CPU 179 s, rows 3,032,622, model 85 MB (Backup step in XMLA trace)
- Refresh request 8b927a34-3f30-4e61-8270-7a72d3ac4a6c, 2026-11-24T19:34:17.403 to 2026-11-24T19:35:43.157, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v21-pq-group-by on PPU data-1m-v1: refreshed, peak 3,478 MB (2026-11-20T14:00:44Z).
  - Peak change: -52 MB (-1.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 3,426 MB vs 604 MB (+2,822 MB), Power Query 3,252 MB vs 529 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 102,281 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (116%); F16 5,001 MB: fits (69%); F32 10,121 MB: fits (34%); F64 25,481 MB: fits (13%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (116%); F2-sql 2,947 MB: OVER (116%); F64-NE 25,481 MB: fits (13%); F64-NE-csv 25,481 MB: fits (13%); F64-NE-api 25,481 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  b551b92f-7694-4efc-9e6f-4c13eaec6dcf TabularSequencePoint         76.8     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh         75.1     2.1       0
                         Customer Stats.Customer Stats           ExecuteSql         64.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         59.4    17.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.5    17.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         56.1    17.1 2349091
                         Customer Stats.Customer Stats              Process         10.8     2.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.4    11.4       0
                         Customer Stats.Customer Stats             ReadData         10.3     1.7  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.2    10.2       0
                                                  <NA>               Commit          5.6     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.5     1.8       0
```

## Log

```
2026-11-24T19:33:38Z run 20261124T193129Z-v21-c166: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T19:33:44Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T19:33:46Z PPU: v21-pq-group-by is b551b92f-7694-4efc-9e6f-4c13eaec6dcf, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T19:34:13Z PPU: model size in memory before the refresh: 118.6 MB
2026-11-24T19:34:17Z PPU: trace started (full)
2026-11-24T19:34:17Z PPU: refresh started, request 8b927a34-3f30-4e61-8270-7a72d3ac4a6c
2026-11-24T19:35:57Z PPU: refresh refreshed (Completed) 
2026-11-24T19:36:28Z PPU: trace captured 272 events: ProgressReportEnd 254, CommandEnd 10, ExecutionMetrics 8
2026-11-24T19:36:29Z PPU: model size in memory right after the refresh: 118.6 MB
```
