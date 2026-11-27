# Harness run 20261122T122815Z-v99j-b30f

- Task: refresh
- Variant: v99j-buffer-stg-customer
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"}
- Notebook run: 7ffad9b3-a22f-43f0-9be4-cbba5a8d9f3b
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 22,929 MB, Power Query 22,786 MB, duration 23 min, CPU 4,298 s, rows 38,422,496, model 536 MB (Backup step in SemanticModelLogs)
- Refresh request 2569dce3-38d2-4368-aa76-7fa8bc32f0fe, 2026-11-22T12:31:07.7 to 2026-11-22T12:53:51.193, workspace at 3f3664b, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99j-buffer-stg-customer on F64 data-1m-v1: failed, peak 503 MB (2026-11-20T15:31:47Z).
  - Peak change: +22,426 MB (+4458.4%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 22,929 MB vs 667 MB (+22,262 MB), Power Query 22,786 MB vs 592 MB, model 536 MB vs 73 MB.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 24,939 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (953%); F16 4,459 MB: OVER (514%); F32 9,579 MB: OVER (239%); F64 24,939 MB: fits (92%); PPU 101,739 MB: fits (23%); F2-csv 2,405 MB: OVER (953%); F2-sql 2,405 MB: OVER (953%); F64-NE 24,939 MB: fits (92%); F64-NE-csv 24,939 MB: fits (92%); F64-NE-api 24,939 MB: fits (92%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            49b9c9d3-9a88-4664-8d54-995932ee7dc2 TabularSequencePoint       1351.4     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1325.3    73.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1084.7    23.9       0
                           Sales Flat.Sales Flat              Process        805.5    73.5       0
                           Sales Flat.Sales Flat             ReadData        804.8    73.5 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        762.4    23.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        762.1    23.8 2349091
                           Sales Flat.Sales Flat           ExecuteSql        519.7     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        322.2     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        295.4     2.5       0
                   Customer Stats.Customer Stats           ExecuteSql        188.5     0.0       0
                   Customer Stats.Customer Stats              Process        106.8     2.5       0
```

## Log

```
2026-11-22T12:30:29Z run 20261122T122815Z-v99j-b30f: variant=v99j-buffer-stg-customer data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"} pipeline_run=b30f4c80-5266-4e8b-a447-a26338dde8cd
2026-11-22T12:30:43Z F64: workspace already at 3f3664b0c9f3f69adfe71227615b57f4f9e5871a
2026-11-22T12:30:44Z F64: v99j-buffer-stg-customer is 49b9c9d3-9a88-4664-8d54-995932ee7dc2, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T12:31:07Z F64: model size in memory before the refresh: 660.7 MB
2026-11-22T12:31:07Z F64: refresh started, request 2569dce3-38d2-4368-aa76-7fa8bc32f0fe
2026-11-22T12:54:21Z F64: refresh refreshed (Completed) 
2026-11-22T12:54:21Z F64: monitoring database Monitoring KQL database
2026-11-22T12:55:10Z F64: ExecutionMetrics event found
2026-11-22T12:55:13Z F64: model size in memory right after the refresh: 662.8 MB
```
