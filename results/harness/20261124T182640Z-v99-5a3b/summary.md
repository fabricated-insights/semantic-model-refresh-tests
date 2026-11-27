# Harness run 20261124T182640Z-v99-5a3b

- Task: refresh
- Variant: v99-kitchen-sink
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 02759a8a-b220-4bdb-986e-33996f1c6d76
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 19,266 MB, Power Query 19,134 MB, duration 11 min, CPU 1,241 s, rows 40,515,912, model 620 MB (Backup step in SemanticModelLogs)
- Refresh request e4be2260-4c23-4615-80e4-b54d0abcba5c, 2026-11-24T18:28:41.703 to 2026-11-24T18:39:28.127, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99-kitchen-sink on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 744 MB. The refresh may use the SKU maximum minus this: 24,856 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,322 MB: OVER (830%); F16 4,376 MB: OVER (440%); F32 9,496 MB: OVER (203%); F64 24,856 MB: fits (78%); PPU 101,656 MB: fits (19%); F2-csv 2,322 MB: OVER (830%); F2-sql 2,322 MB: OVER (830%); F64-NE 24,856 MB: fits (78%); F64-NE-csv 24,856 MB: fits (78%); F64-NE-api 24,856 MB: fits (78%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            768aac35-6135-47bf-bbb0-c54b0aa43296 TabularSequencePoint        636.0     0.2       0
                           Sales Flat.Sales Flat       TabularRefresh        489.7    35.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        303.1    13.9       0
                           Sales Flat.Sales Flat           ExecuteSql        254.3     0.0       0
                           Sales Flat.Sales Flat              Process        235.4    35.6       0
                           Sales Flat.Sales Flat             ReadData        235.1    35.6 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        182.3    13.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        182.1    13.9 2349091
                   Customer Stats.Customer Stats       TabularRefresh        128.6     1.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        120.8     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        106.0     0.0       0
                           Sales Copy.Sales Copy       TabularRefresh         26.1    24.3       0
```

## Log

```
2026-11-24T18:28:04Z run 20261124T182640Z-v99-5a3b: variant=v99-kitchen-sink data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=5a3bb3c9-a83e-4bc8-aa19-8e5655dea59f
2026-11-24T18:28:18Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T18:28:19Z F64: v99-kitchen-sink is 768aac35-6135-47bf-bbb0-c54b0aa43296, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T18:28:41Z F64: model size in memory before the refresh: 744.1 MB
2026-11-24T18:28:41Z F64: refresh started, request e4be2260-4c23-4615-80e4-b54d0abcba5c
2026-11-24T18:39:53Z F64: refresh refreshed (Completed) 
2026-11-24T18:39:54Z F64: monitoring database Monitoring KQL database
2026-11-24T18:40:43Z F64: ExecutionMetrics event found
2026-11-24T18:40:46Z F64: model size in memory right after the refresh: 744.1 MB
```
