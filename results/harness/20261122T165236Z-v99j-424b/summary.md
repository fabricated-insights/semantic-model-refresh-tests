# Harness run 20261122T165236Z-v99j-424b

- Task: refresh
- Variant: v99j-buffer-stg-customer
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: 27fd43e1-3e96-4b8a-bce1-0dbed76093de
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 22,969 MB, Power Query 22,824 MB, duration 17 min, CPU 3,522 s, rows 38,422,496, model 536 MB (Backup step in SemanticModelLogs)
- Refresh request 86789b72-9749-4440-9f56-757c1fdbbd25, 2026-11-22T16:53:36.933 to 2026-11-22T17:11:17.14, workspace at 3b2cde4, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99j-buffer-stg-customer on F64 data-1m-v1: refreshed, peak 22,929 MB (2026-11-22T12:55:11Z).
  - Peak change: +40 MB (+0.2%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 22,969 MB vs 667 MB (+22,302 MB), Power Query 22,824 MB vs 592 MB, model 536 MB vs 73 MB.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 24,937 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,403 MB: OVER (956%); F16 4,457 MB: OVER (515%); F32 9,577 MB: OVER (240%); F64 24,937 MB: fits (92%); PPU 101,737 MB: fits (23%); F2-csv 2,403 MB: OVER (956%); F2-sql 2,403 MB: OVER (956%); F64-NE 24,937 MB: fits (92%); F64-NE-csv 24,937 MB: fits (92%); F64-NE-api 24,937 MB: fits (92%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            49b9c9d3-9a88-4664-8d54-995932ee7dc2 TabularSequencePoint       1047.8     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1020.2    81.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1001.2    25.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        654.4    25.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        654.0    25.5 2349091
                           Sales Flat.Sales Flat           ExecuteSql        518.9     0.0       0
                           Sales Flat.Sales Flat              Process        501.1    81.4       0
                           Sales Flat.Sales Flat             ReadData        498.4    81.4 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        346.8     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        306.2     2.3       0
                   Customer Stats.Customer Stats           ExecuteSql        186.7     0.0       0
                   Customer Stats.Customer Stats              Process        119.4     2.2       0
```

## Log

```
2026-11-22T16:53:01Z run 20261122T165236Z-v99j-424b: variant=v99j-buffer-stg-customer data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=424b4181-3372-4d12-873b-425059b1a875
2026-11-22T16:53:17Z F64: workspace already at 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef
2026-11-22T16:53:19Z F64: v99j-buffer-stg-customer is 49b9c9d3-9a88-4664-8d54-995932ee7dc2, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T16:53:36Z F64: model size in memory before the refresh: 662.8 MB
2026-11-22T16:53:37Z F64: refresh started, request 86789b72-9749-4440-9f56-757c1fdbbd25
2026-11-22T17:11:19Z F64: refresh refreshed (Completed) 
2026-11-22T17:11:20Z F64: monitoring database Monitoring KQL database
2026-11-22T17:13:56Z F64: ExecutionMetrics event found
2026-11-22T17:13:59Z F64: model size in memory right after the refresh: 662.8 MB
```
