# Harness run 20261124T185922Z-v99-5a3b

- Task: refresh
- Variant: v99-kitchen-sink
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 9c3f0466-b2d2-49e3-b91c-1b5350a8e5fe
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 22,051 MB, Power Query 21,637 MB, duration 9 min, CPU 1,038 s, rows 40,515,912, model 620 MB (Backup step in SemanticModelLogs)
- Refresh request 2a1f232a-ccbc-423b-96c7-8b26f6b01066, 2026-11-24T19:02:07.367 to 2026-11-24T19:10:56.907, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99-kitchen-sink on F64 data-1m-v1: refreshed, peak 19,266 MB (2026-11-24T18:40:44Z).
  - Peak change: +2,785 MB (+14.5%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 744 MB. The refresh may use the SKU maximum minus this: 24,856 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,322 MB: OVER (950%); F16 4,376 MB: OVER (504%); F32 9,496 MB: OVER (232%); F64 24,856 MB: fits (89%); PPU 101,656 MB: fits (22%); F2-csv 2,322 MB: OVER (950%); F2-sql 2,322 MB: OVER (950%); F64-NE 24,856 MB: fits (89%); F64-NE-csv 24,856 MB: fits (89%); F64-NE-api 24,856 MB: fits (89%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            768aac35-6135-47bf-bbb0-c54b0aa43296 TabularSequencePoint        517.4     0.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        312.5    12.8       0
                           Sales Flat.Sales Flat       TabularRefresh        293.7    38.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        197.9    12.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        197.8    12.8 2349091
                   Customer Stats.Customer Stats       TabularRefresh        188.5     1.2       0
                           Sales Flat.Sales Flat           ExecuteSql        146.8     0.0       0
                           Sales Flat.Sales Flat              Process        146.8    38.4       0
                           Sales Flat.Sales Flat             ReadData        146.5    38.4 2349091
                   Customer Stats.Customer Stats           ExecuteSql        114.7     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        114.5     0.0       0
                   Customer Stats.Customer Stats              Process         73.8     1.1       0
```

## Log

```
2026-11-24T19:01:28Z run 20261124T185922Z-v99-5a3b: variant=v99-kitchen-sink data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=5a3bb3c9-a83e-4bc8-aa19-8e5655dea59f
2026-11-24T19:01:36Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T19:01:37Z F64: v99-kitchen-sink is 768aac35-6135-47bf-bbb0-c54b0aa43296, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T19:02:07Z F64: model size in memory before the refresh: 744.1 MB
2026-11-24T19:02:07Z F64: refresh started, request 2a1f232a-ccbc-423b-96c7-8b26f6b01066
2026-11-24T19:11:19Z F64: refresh refreshed (Completed) 
2026-11-24T19:11:20Z F64: monitoring database Monitoring KQL database
2026-11-24T19:12:55Z F64: ExecutionMetrics event found
2026-11-24T19:12:58Z F64: model size in memory right after the refresh: 744.1 MB
```
