# Harness run 20261124T191342Z-v99-5a3b

- Task: refresh
- Variant: v99-kitchen-sink
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: d2247954-fa63-4ed4-8cea-c0ecbcc41406
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 11,608 MB, Power Query 11,050 MB, duration 14 min, CPU 966 s, rows 40,515,912, model 620 MB (Backup step in SemanticModelLogs)
- Refresh request c94ba566-7f13-40ba-82d0-cc093903ccd0, 2026-11-24T19:15:09.153 to 2026-11-24T19:28:56.007, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99-kitchen-sink on F64 data-1m-v1: refreshed, peak 11,472 MB (2026-11-24T18:59:00Z).
  - Peak change: +136 MB (+1.2%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 744 MB. The refresh may use the SKU maximum minus this: 24,856 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,322 MB: OVER (500%); F16 4,376 MB: OVER (265%); F32 9,496 MB: OVER (122%); F64 24,856 MB: fits (47%); PPU 101,656 MB: fits (11%); F2-csv 2,322 MB: OVER (500%); F2-sql 2,322 MB: OVER (500%); F64-NE 24,856 MB: fits (47%); F64-NE-csv 24,856 MB: fits (47%); F64-NE-api 24,856 MB: fits (47%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            768aac35-6135-47bf-bbb0-c54b0aa43296 TabularSequencePoint        815.1     0.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        414.4    13.3       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        223.6     0.0       0
                           Sales Flat.Sales Flat       TabularRefresh        212.8    37.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        190.8    13.3       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        190.6    13.3 2349091
                           Sales Flat.Sales Flat           ExecuteSql        128.6     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        120.6     1.3       0
                   Customer Stats.Customer Stats           ExecuteSql         98.7     0.0       0
                           Sales Flat.Sales Flat              Process         84.2    37.9       0
                           Sales Flat.Sales Flat             ReadData         84.0    37.9 2349091
                           Sales Copy.Sales Copy       TabularRefresh         24.8    23.1       0
```

## Log

```
2026-11-24T19:14:32Z run 20261124T191342Z-v99-5a3b: variant=v99-kitchen-sink data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=5a3bb3c9-a83e-4bc8-aa19-8e5655dea59f
2026-11-24T19:14:45Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T19:14:46Z F64: v99-kitchen-sink is 768aac35-6135-47bf-bbb0-c54b0aa43296, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T19:15:09Z F64: model size in memory before the refresh: 744.1 MB
2026-11-24T19:15:09Z F64: refresh started, request c94ba566-7f13-40ba-82d0-cc093903ccd0
2026-11-24T19:29:21Z F64: refresh refreshed (Completed) 
2026-11-24T19:29:21Z F64: monitoring database Monitoring KQL database
2026-11-24T19:30:57Z F64: ExecutionMetrics event found
2026-11-24T19:31:00Z F64: model size in memory right after the refresh: 744.1 MB
```
