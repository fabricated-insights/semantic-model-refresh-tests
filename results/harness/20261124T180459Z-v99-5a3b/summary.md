# Harness run 20261124T180459Z-v99-5a3b

- Task: refresh
- Variant: v99-kitchen-sink
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: ed1c6acb-b113-4e57-8446-d492708f3605
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 11,210 MB, Power Query 10,842 MB, duration 17 min, CPU 1,232 s, rows 40,515,912, model 620 MB (Backup step in SemanticModelLogs)
- Refresh request e9f0dd3d-3293-43cc-8bdf-d472397e9524, 2026-11-24T18:06:45.607 to 2026-11-24T18:24:26.73, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99-kitchen-sink on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (366%); F16 5,120 MB: OVER (219%); F32 10,240 MB: OVER (109%); F64 25,600 MB: fits (44%); PPU 102,400 MB: fits (11%); F2-csv 3,066 MB: OVER (366%); F2-sql 3,066 MB: OVER (366%); F64-NE 25,600 MB: fits (44%); F64-NE-csv 25,600 MB: fits (44%); F64-NE-api 25,600 MB: fits (44%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            768aac35-6135-47bf-bbb0-c54b0aa43296 TabularSequencePoint       1049.3     0.2       0
                           Sales Flat.Sales Flat       TabularRefresh        448.9    37.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        407.2    12.9       0
                           Sales Flat.Sales Flat           ExecuteSql        248.5     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        206.4    12.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        206.2    12.8 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        200.8     0.0       0
                           Sales Flat.Sales Flat              Process        200.3    36.9       0
                           Sales Flat.Sales Flat             ReadData        200.1    36.9 2349091
                   Customer Stats.Customer Stats       TabularRefresh        119.1     1.3       0
                   Customer Stats.Customer Stats           ExecuteSql         97.2     0.0       0
                           Sales Copy.Sales Copy       TabularRefresh         25.1    23.5       0
```

## Log

```
2026-11-24T18:06:10Z run 20261124T180459Z-v99-5a3b: variant=v99-kitchen-sink data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=5a3bb3c9-a83e-4bc8-aa19-8e5655dea59f
2026-11-24T18:06:19Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T18:06:22Z F64: v99-kitchen-sink is 768aac35-6135-47bf-bbb0-c54b0aa43296, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T18:06:45Z F64: model size in memory before the refresh: 0.1 MB
2026-11-24T18:06:45Z F64: refresh started, request e9f0dd3d-3293-43cc-8bdf-d472397e9524
2026-11-24T18:24:28Z F64: refresh refreshed (Completed) 
2026-11-24T18:24:29Z F64: monitoring database Monitoring KQL database
2026-11-24T18:26:04Z F64: ExecutionMetrics event found
2026-11-24T18:26:07Z F64: model size in memory right after the refresh: 744.1 MB
```
