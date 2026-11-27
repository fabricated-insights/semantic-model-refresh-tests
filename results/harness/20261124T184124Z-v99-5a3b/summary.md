# Harness run 20261124T184124Z-v99-5a3b

- Task: refresh
- Variant: v99-kitchen-sink
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 5a1b753a-bc4b-4873-961b-99f476f9a609
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 11,472 MB, Power Query 11,024 MB, duration 12 min, CPU 784 s, rows 40,515,912, model 620 MB (Backup step in SemanticModelLogs)
- Refresh request 09be863d-3219-450e-84a3-7b43142aa735, 2026-11-24T18:45:11.11 to 2026-11-24T18:57:05.797, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99-kitchen-sink on F64 data-1m-v1: refreshed, peak 11,210 MB (2026-11-24T18:26:05Z).
  - Peak change: +262 MB (+2.3%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 744 MB. The refresh may use the SKU maximum minus this: 24,856 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,322 MB: OVER (494%); F16 4,376 MB: OVER (262%); F32 9,496 MB: OVER (121%); F64 24,856 MB: fits (46%); PPU 101,656 MB: fits (11%); F2-csv 2,322 MB: OVER (494%); F2-sql 2,322 MB: OVER (494%); F64-NE 24,856 MB: fits (46%); F64-NE-csv 24,856 MB: fits (46%); F64-NE-api 24,856 MB: fits (46%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            768aac35-6135-47bf-bbb0-c54b0aa43296 TabularSequencePoint        702.1     0.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        297.0    13.1       0
                           Sales Flat.Sales Flat       TabularRefresh        220.8    35.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        151.1    13.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        151.0    13.1 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        145.8     0.0       0
                           Sales Flat.Sales Flat           ExecuteSql        132.2     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        117.8     1.3       0
                   Customer Stats.Customer Stats           ExecuteSql         92.1     0.0       0
                           Sales Flat.Sales Flat              Process         88.5    35.8       0
                           Sales Flat.Sales Flat             ReadData         88.3    35.8 2349091
                   Customer Stats.Customer Stats              Process         25.7     1.3       0
```

## Log

```
2026-11-24T18:44:24Z run 20261124T184124Z-v99-5a3b: variant=v99-kitchen-sink data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=5a3bb3c9-a83e-4bc8-aa19-8e5655dea59f
2026-11-24T18:44:42Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T18:44:44Z F64: v99-kitchen-sink is 768aac35-6135-47bf-bbb0-c54b0aa43296, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T18:45:10Z F64: model size in memory before the refresh: 744.1 MB
2026-11-24T18:45:11Z F64: refresh started, request 09be863d-3219-450e-84a3-7b43142aa735
2026-11-24T18:57:23Z F64: refresh refreshed (Completed) 
2026-11-24T18:57:23Z F64: monitoring database Monitoring KQL database
2026-11-24T18:58:59Z F64: ExecutionMetrics event found
2026-11-24T18:59:01Z F64: model size in memory right after the refresh: 744.1 MB
```
