# Harness run 20261122T114944Z-v99f-b30f

- Task: refresh
- Variant: v99f-calc-tables
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"}
- Notebook run: 51c238ab-64ac-4df7-9d80-249c72a87a61
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 22,929 MB, Power Query 22,777 MB, duration 16 min, CPU 2,395 s, rows 36,073,405, model 361 MB (Backup step in SemanticModelLogs)
- Refresh request e73a5d7b-2bfb-4ef3-a3b1-d3a7db887cea, 2026-11-22T11:52:39.117 to 2026-11-22T12:08:22.447, workspace at 3f3664b, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99f-calc-tables on F64 data-1m-v1: failed, peak 385 MB (2026-11-20T15:07:36Z).
  - Peak change: +22,544 MB (+5855.6%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 22,929 MB vs 667 MB (+22,262 MB), Power Query 22,777 MB vs 592 MB, model 361 MB vs 73 MB.
- Model size in memory when the full refresh started: 386 MB. The refresh may use the SKU maximum minus this: 25,214 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,680 MB: OVER (855%); F16 4,734 MB: OVER (484%); F32 9,854 MB: OVER (233%); F64 25,214 MB: fits (91%); PPU 102,014 MB: fits (22%); F2-csv 2,680 MB: OVER (855%); F2-sql 2,680 MB: OVER (855%); F64-NE 25,214 MB: fits (91%); F64-NE-csv 25,214 MB: fits (91%); F64-NE-api 25,214 MB: fits (91%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            841b2a42-15a1-46af-911e-9d8fc71b8909 TabularSequencePoint        931.1     0.2       0
                           Sales Flat.Sales Flat       TabularRefresh        896.6    42.2       0
                           Sales Flat.Sales Flat              Process        559.1    42.2       0
                           Sales Flat.Sales Flat             ReadData        558.9    42.1 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        553.8    12.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        374.4    12.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        374.3    12.6 2349091
                           Sales Flat.Sales Flat           ExecuteSql        337.2     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        179.2     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        165.7     1.3       0
                   Customer Stats.Customer Stats           ExecuteSql        101.0     0.0       0
                   Customer Stats.Customer Stats              Process         64.5     1.3       0
```

## Log

```
2026-11-22T11:51:56Z run 20261122T114944Z-v99f-b30f: variant=v99f-calc-tables data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"} pipeline_run=b30f4c80-5266-4e8b-a447-a26338dde8cd
2026-11-22T11:52:10Z F64: workspace already at 3f3664b0c9f3f69adfe71227615b57f4f9e5871a
2026-11-22T11:52:15Z F64: v99f-calc-tables is 841b2a42-15a1-46af-911e-9d8fc71b8909, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T11:52:39Z F64: model size in memory before the refresh: 385.7 MB
2026-11-22T11:52:39Z F64: refresh started, request e73a5d7b-2bfb-4ef3-a3b1-d3a7db887cea
2026-11-22T12:08:51Z F64: refresh refreshed (Completed) 
2026-11-22T12:08:51Z F64: monitoring database Monitoring KQL database
2026-11-22T12:09:40Z F64: ExecutionMetrics event found
2026-11-22T12:09:59Z F64: model size in memory right after the refresh: 491.7 MB
```
