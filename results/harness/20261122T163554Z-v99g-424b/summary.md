# Harness run 20261122T163554Z-v99g-424b

- Task: refresh
- Variant: v99g-sales-copy
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: 19e17824-dc13-4823-86ad-a02a78faa89a
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 22,930 MB, Power Query 22,818 MB, duration 13 min, CPU 2,191 s, rows 38,422,496, model 536 MB (Backup step in SemanticModelLogs)
- Refresh request 7089016d-49e6-46e5-a018-f26f635a10ba, 2026-11-22T16:36:48.087 to 2026-11-22T16:49:41.27, workspace at 3b2cde4, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99g-sales-copy on F64 data-1m-v1: refreshed, peak 22,858 MB (2026-11-22T12:27:50Z).
  - Peak change: +72 MB (+0.3%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 22,930 MB vs 667 MB (+22,263 MB), Power Query 22,818 MB vs 592 MB, model 536 MB vs 73 MB.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 24,939 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (953%); F16 4,459 MB: OVER (514%); F32 9,579 MB: OVER (239%); F64 24,939 MB: fits (92%); PPU 101,739 MB: fits (23%); F2-csv 2,405 MB: OVER (953%); F2-sql 2,405 MB: OVER (953%); F64-NE 24,939 MB: fits (92%); F64-NE-csv 24,939 MB: fits (92%); F64-NE-api 24,939 MB: fits (92%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            7019bbb5-e7cd-4985-bc14-7af18c43cc4e TabularSequencePoint        762.6     0.2       0
                           Sales Flat.Sales Flat       TabularRefresh        720.1    43.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        640.9    14.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        456.9    14.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        456.8    14.0 2349091
                           Sales Flat.Sales Flat              Process        365.2    42.9       0
                           Sales Flat.Sales Flat             ReadData        364.9    42.9 2349091
                           Sales Flat.Sales Flat           ExecuteSql        354.8     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        185.5     1.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        183.9     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        105.8     0.0       0
                   Customer Stats.Customer Stats              Process         79.6     1.4       0
```

## Log

```
2026-11-22T16:36:16Z run 20261122T163554Z-v99g-424b: variant=v99g-sales-copy data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=424b4181-3372-4d12-873b-425059b1a875
2026-11-22T16:36:29Z F64: workspace already at 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef
2026-11-22T16:36:31Z F64: v99g-sales-copy is 7019bbb5-e7cd-4985-bc14-7af18c43cc4e, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T16:36:48Z F64: model size in memory before the refresh: 660.7 MB
2026-11-22T16:36:48Z F64: refresh started, request 7089016d-49e6-46e5-a018-f26f635a10ba
2026-11-22T16:50:00Z F64: refresh refreshed (Completed) 
2026-11-22T16:50:00Z F64: monitoring database Monitoring KQL database
2026-11-22T16:51:36Z F64: ExecutionMetrics event found
2026-11-22T16:51:38Z F64: model size in memory right after the refresh: 662.8 MB
```
