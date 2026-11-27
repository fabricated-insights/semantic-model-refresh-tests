# Harness run 20261125T050819Z-v99i-c166

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 1125c9ef-6490-4e49-aaed-a503dae72794
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 25,889 MB, Power Query 25,752 MB, duration 40 min, CPU 8,573 s, rows 38,422,496, model 536 MB (Backup step in XMLA trace)
- Refresh request ecacd40b-20f1-450b-a362-b2473098040b, 2026-11-25T05:11:28.183 to 2026-11-25T05:51:33.543, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on PPU data-1m-v1: refreshed, peak 25,736 MB (2026-11-24T23:44:11Z).
  - Peak change: +153 MB (+0.6%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 25,889 MB vs 604 MB (+25,285 MB), Power Query 25,752 MB vs 529 MB, model 536 MB vs 73 MB.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 101,737 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,403 MB: OVER (1077%); F16 4,457 MB: OVER (581%); F32 9,577 MB: OVER (270%); F64 24,937 MB: OVER (104%); PPU 101,737 MB: fits (25%); F2-csv 2,403 MB: OVER (1077%); F2-sql 2,403 MB: OVER (1077%); F64-NE 24,937 MB: OVER (104%); F64-NE-csv 24,937 MB: OVER (104%); F64-NE-api 24,937 MB: OVER (104%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            c22581d6-175d-489e-b120-eb36a486ebd1 TabularSequencePoint       2391.5     0.4       0
                           Sales Flat.Sales Flat       TabularRefresh       2333.0    68.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       2111.2    24.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1358.9    24.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1358.5    24.1 2349091
                           Sales Flat.Sales Flat           ExecuteSql       1173.3     0.0       0
                           Sales Flat.Sales Flat              Process       1159.5    68.6       0
                           Sales Flat.Sales Flat             ReadData       1158.8    68.5 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        752.2     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        689.9     2.5       0
                   Customer Stats.Customer Stats           ExecuteSql        427.1     0.0       0
                   Customer Stats.Customer Stats              Process        262.7     2.5       0
```

## Log

```
2026-11-25T05:10:40Z run 20261125T050819Z-v99i-c166: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T05:10:51Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T05:10:52Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T05:11:24Z PPU: model size in memory before the refresh: 662.8 MB
2026-11-25T05:11:28Z PPU: trace started (full)
2026-11-25T05:11:28Z PPU: refresh started, request ecacd40b-20f1-450b-a362-b2473098040b
2026-11-25T05:51:45Z PPU: refresh refreshed (Completed) 
2026-11-25T05:52:16Z PPU: trace captured 818 events: ProgressReportEnd 798, ExecutionMetrics 10, CommandEnd 10
2026-11-25T05:52:17Z PPU: model size in memory right after the refresh: 662.8 MB
```
