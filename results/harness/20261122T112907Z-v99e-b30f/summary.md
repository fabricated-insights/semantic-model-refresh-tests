# Harness run 20261122T112907Z-v99e-b30f

- Task: refresh
- Variant: v99e-sales-flat
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"}
- Notebook run: 084e9914-7009-4e75-94b1-b5e608cc755c
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 22,877 MB, Power Query 22,754 MB, duration 17 min, CPU 3,358 s, rows 24,459,705, model 323 MB (Backup step in SemanticModelLogs)
- Refresh request 01dd94a9-de8f-4d40-84ea-649e63a70713, 2026-11-22T11:30:29.177 to 2026-11-22T11:48:05.627, workspace at 3f3664b, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99e-sales-flat on F64 data-1m-v1: failed, peak 290 MB (2026-11-20T15:00:49Z).
  - Peak change: +22,587 MB (+7788.6%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 22,877 MB vs 667 MB (+22,210 MB), Power Query 22,754 MB vs 592 MB, model 323 MB vs 73 MB.
- Model size in memory when the full refresh started: 357 MB. The refresh may use the SKU maximum minus this: 25,243 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,709 MB: OVER (844%); F16 4,763 MB: OVER (480%); F32 9,883 MB: OVER (231%); F64 25,243 MB: fits (91%); PPU 102,043 MB: fits (22%); F2-csv 2,709 MB: OVER (844%); F2-sql 2,709 MB: OVER (844%); F64-NE 25,243 MB: fits (91%); F64-NE-csv 25,243 MB: fits (91%); F64-NE-api 25,243 MB: fits (91%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            b8cd0fd3-0d59-484f-8fea-ac343761db7b TabularSequencePoint       1035.3     0.3       0
                           Sales Flat.Sales Flat       TabularRefresh       1020.1    70.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        965.1    24.3       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        610.5    24.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        610.3    24.2 2349091
                           Sales Flat.Sales Flat           ExecuteSql        596.1     0.0       0
                           Sales Flat.Sales Flat              Process        423.8    70.3       0
                           Sales Flat.Sales Flat             ReadData        423.2    70.3 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        354.4     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        330.9     2.4       0
                   Customer Stats.Customer Stats           ExecuteSql        206.6     0.0       0
                   Customer Stats.Customer Stats              Process        124.3     2.4       0
```

## Log

```
2026-11-22T11:29:58Z run 20261122T112907Z-v99e-b30f: variant=v99e-sales-flat data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"} pipeline_run=b30f4c80-5266-4e8b-a447-a26338dde8cd
2026-11-22T11:30:03Z F64: workspace already at 3f3664b0c9f3f69adfe71227615b57f4f9e5871a
2026-11-22T11:30:11Z F64: v99e-sales-flat is b8cd0fd3-0d59-484f-8fea-ac343761db7b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T11:30:29Z F64: model size in memory before the refresh: 356.6 MB
2026-11-22T11:30:29Z F64: refresh started, request 01dd94a9-de8f-4d40-84ea-649e63a70713
2026-11-22T11:48:12Z F64: refresh refreshed (Completed) 
2026-11-22T11:48:12Z F64: monitoring database Monitoring KQL database
2026-11-22T11:48:30Z F64: ExecutionMetrics event found
2026-11-22T11:49:07Z F64: model size in memory right after the refresh: 459.7 MB
```
