# Harness run 20261124T230220Z-v99i-c166

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 33bf8ac1-0252-4f48-8981-fc5cb43d2b73
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 25,736 MB, Power Query 25,586 MB, duration 38 min, CPU 8,137 s, rows 38,422,496, model 534 MB (Backup step in XMLA trace)
- Refresh request e59ae655-fde5-494b-a28f-e0b07aa61189, 2026-11-24T23:05:23.547 to 2026-11-24T23:43:28.353, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on PPU data-1m-v1: refreshed, peak 25,740 MB (2026-11-22T23:11:26Z).
  - Peak change: -4 MB (-0.0%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 25,736 MB vs 604 MB (+25,132 MB), Power Query 25,586 MB vs 529 MB, model 534 MB vs 73 MB.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 101,737 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,403 MB: OVER (1071%); F16 4,457 MB: OVER (577%); F32 9,577 MB: OVER (269%); F64 24,937 MB: OVER (103%); PPU 101,737 MB: fits (25%); F2-csv 2,403 MB: OVER (1071%); F2-sql 2,403 MB: OVER (1071%); F64-NE 24,937 MB: OVER (103%); F64-NE-csv 24,937 MB: OVER (103%); F64-NE-api 24,937 MB: OVER (103%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            c22581d6-175d-489e-b120-eb36a486ebd1 TabularSequencePoint       2271.9     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       2237.2    64.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1978.2    22.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1171.0    22.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1170.7    22.3 2349091
                           Sales Flat.Sales Flat           ExecuteSql       1122.6     0.0       0
                           Sales Flat.Sales Flat              Process       1114.4    64.5       0
                           Sales Flat.Sales Flat             ReadData       1113.8    64.5 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        807.0     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        742.1     2.5       0
                   Customer Stats.Customer Stats           ExecuteSql        463.1     0.0       0
                   Customer Stats.Customer Stats              Process        278.8     2.5       0
```

## Log

```
2026-11-24T23:04:40Z run 20261124T230220Z-v99i-c166: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T23:04:49Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T23:04:51Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T23:05:20Z PPU: model size in memory before the refresh: 662.8 MB
2026-11-24T23:05:23Z PPU: trace started (full)
2026-11-24T23:05:23Z PPU: refresh started, request e59ae655-fde5-494b-a28f-e0b07aa61189
2026-11-24T23:43:39Z PPU: refresh refreshed (Completed) 
2026-11-24T23:44:11Z PPU: trace captured 818 events: ProgressReportEnd 798, ExecutionMetrics 10, CommandEnd 10
2026-11-24T23:44:12Z PPU: model size in memory right after the refresh: 660.7 MB
```
