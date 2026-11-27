# Harness run 20261124T192515Z-v21-c166

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 1fffc224-9025-4abf-9f27-61bc120168c6
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 3,455 MB, Power Query 3,271 MB, duration 1 min, CPU 175 s, rows 3,032,622, model 85 MB (Backup step in XMLA trace)
- Refresh request ab75198d-1c5d-4870-b102-38c6d843753f, 2026-11-24T19:28:38 to 2026-11-24T19:30:08.39, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v21-pq-group-by on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 102,281 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (117%); F16 5,001 MB: fits (69%); F32 10,121 MB: fits (34%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (117%); F2-sql 2,947 MB: OVER (117%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  b551b92f-7694-4efc-9e6f-4c13eaec6dcf TabularSequencePoint         80.8     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh         75.2     2.2       0
                         Customer Stats.Customer Stats           ExecuteSql         65.0     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         56.9    18.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.2    18.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         55.6    18.6 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.8    11.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.6    10.6       0
                         Customer Stats.Customer Stats              Process         10.2     2.1       0
                         Customer Stats.Customer Stats             ReadData          9.7     1.8  471482
                                                  <NA>               Commit          7.0     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.1     1.7       0
```

## Log

```
2026-11-24T19:27:55Z run 20261124T192515Z-v21-c166: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T19:28:03Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T19:28:05Z PPU: v21-pq-group-by is b551b92f-7694-4efc-9e6f-4c13eaec6dcf, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T19:28:34Z PPU: model size in memory before the refresh: 118.6 MB
2026-11-24T19:28:37Z PPU: trace started (full)
2026-11-24T19:28:38Z PPU: refresh started, request ab75198d-1c5d-4870-b102-38c6d843753f
2026-11-24T19:30:18Z PPU: refresh refreshed (Completed) 
2026-11-24T19:30:49Z PPU: trace captured 272 events: ProgressReportEnd 254, CommandEnd 10, ExecutionMetrics 8
2026-11-24T19:30:49Z PPU: model size in memory right after the refresh: 118.6 MB
```
