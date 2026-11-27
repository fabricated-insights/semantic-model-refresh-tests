# Harness run 20261122T162024Z-v99f-424b

- Task: refresh
- Variant: v99f-calc-tables
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: d029abae-34a2-4442-b6ab-da655a0a3eb7
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 22,863 MB, Power Query 22,757 MB, duration 11 min, CPU 1,908 s, rows 36,073,405, model 361 MB (Backup step in SemanticModelLogs)
- Refresh request ffec89b6-e530-4b27-977f-2d04d3ad77bc, 2026-11-22T16:21:45.753 to 2026-11-22T16:33:14.1, workspace at 3b2cde4, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99f-calc-tables on F64 data-1m-v1: refreshed, peak 22,929 MB (2026-11-22T12:09:57Z).
  - Peak change: -66 MB (-0.3%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 22,863 MB vs 667 MB (+22,196 MB), Power Query 22,757 MB vs 592 MB, model 361 MB vs 73 MB.
- Model size in memory when the full refresh started: 386 MB. The refresh may use the SKU maximum minus this: 25,214 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,680 MB: OVER (853%); F16 4,734 MB: OVER (483%); F32 9,854 MB: OVER (232%); F64 25,214 MB: fits (91%); PPU 102,014 MB: fits (22%); F2-csv 2,680 MB: OVER (853%); F2-sql 2,680 MB: OVER (853%); F64-NE 25,214 MB: fits (91%); F64-NE-csv 25,214 MB: fits (91%); F64-NE-api 25,214 MB: fits (91%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            841b2a42-15a1-46af-911e-9d8fc71b8909 TabularSequencePoint        677.9     0.2       0
                           Sales Flat.Sales Flat       TabularRefresh        664.9    38.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        548.9    13.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        360.4    13.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        360.3    13.5 2349091
                           Sales Flat.Sales Flat           ExecuteSql        335.4     0.0       0
                           Sales Flat.Sales Flat              Process        329.3    38.0       0
                           Sales Flat.Sales Flat             ReadData        329.0    38.0 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        188.2     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        179.4     1.4       0
                   Customer Stats.Customer Stats           ExecuteSql        102.1     0.0       0
                   Customer Stats.Customer Stats              Process         77.0     1.4       0
```

## Log

```
2026-11-22T16:21:14Z run 20261122T162024Z-v99f-424b: variant=v99f-calc-tables data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=424b4181-3372-4d12-873b-425059b1a875
2026-11-22T16:21:21Z F64: workspace already at 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef
2026-11-22T16:21:27Z F64: v99f-calc-tables is 841b2a42-15a1-46af-911e-9d8fc71b8909, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T16:21:45Z F64: model size in memory before the refresh: 385.7 MB
2026-11-22T16:21:45Z F64: refresh started, request ffec89b6-e530-4b27-977f-2d04d3ad77bc
2026-11-22T16:33:27Z F64: refresh refreshed (Completed) 
2026-11-22T16:33:27Z F64: monitoring database Monitoring KQL database
2026-11-22T16:35:03Z F64: ExecutionMetrics event found
2026-11-22T16:35:06Z F64: model size in memory right after the refresh: 491.7 MB
```
