# Harness run 20261124T193126Z-v99-5a3b

- Task: refresh
- Variant: v99-kitchen-sink
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 4c1bdc7a-be3e-40ba-a37a-6a7bbe66baf4
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 21,078 MB, Power Query 20,682 MB, duration 12 min, CPU 1,375 s, rows 40,515,912, model 622 MB (Backup step in SemanticModelLogs)
- Refresh request e174d4e4-579e-4771-922d-ed35df901bf5, 2026-11-24T19:32:45.637 to 2026-11-24T19:45:07.12, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99-kitchen-sink on F64 data-1m-v1: refreshed, peak 22,051 MB (2026-11-24T19:12:56Z).
  - Peak change: -973 MB (-4.4%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 744 MB. The refresh may use the SKU maximum minus this: 24,856 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,322 MB: OVER (908%); F16 4,376 MB: OVER (482%); F32 9,496 MB: OVER (222%); F64 24,856 MB: fits (85%); PPU 101,656 MB: fits (21%); F2-csv 2,322 MB: OVER (908%); F2-sql 2,322 MB: OVER (908%); F64-NE 24,856 MB: fits (85%); F64-NE-csv 24,856 MB: fits (85%); F64-NE-api 24,856 MB: fits (85%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            768aac35-6135-47bf-bbb0-c54b0aa43296 TabularSequencePoint        729.8     0.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        513.5    13.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        384.2    13.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        384.1    13.1 2349091
                           Sales Flat.Sales Flat       TabularRefresh        330.0    35.6       0
                           Sales Flat.Sales Flat              Process        174.2    35.5       0
                           Sales Flat.Sales Flat             ReadData        173.9    35.5 2349091
                           Sales Flat.Sales Flat           ExecuteSql        155.6     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        132.2     1.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        129.3     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        104.7     0.0       0
                   Customer Stats.Customer Stats              Process         27.5     1.3       0
```

## Log

```
2026-11-24T19:32:08Z run 20261124T193126Z-v99-5a3b: variant=v99-kitchen-sink data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=5a3bb3c9-a83e-4bc8-aa19-8e5655dea59f
2026-11-24T19:32:23Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T19:32:24Z F64: v99-kitchen-sink is 768aac35-6135-47bf-bbb0-c54b0aa43296, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T19:32:45Z F64: model size in memory before the refresh: 744.1 MB
2026-11-24T19:32:45Z F64: refresh started, request e174d4e4-579e-4771-922d-ed35df901bf5
2026-11-24T19:45:28Z F64: refresh refreshed (Completed) 
2026-11-24T19:45:28Z F64: monitoring database Monitoring KQL database
2026-11-24T19:47:03Z F64: ExecutionMetrics event found
2026-11-24T19:47:06Z F64: model size in memory right after the refresh: 746.5 MB
```
