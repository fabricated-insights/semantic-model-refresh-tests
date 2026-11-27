# Harness run 20261125T042819Z-v99i-c166

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: bceae3cd-270e-4aa1-86f6-52d7a46970b0
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 21,353 MB, Power Query 20,827 MB, duration 35 min, CPU 6,324 s, rows 38,422,496, model 536 MB (Backup step in XMLA trace)
- Refresh request 5fff514a-e6dc-4bd4-8e51-fe50a0a486c7, 2026-11-25T04:31:32.713 to 2026-11-25T05:06:37.95, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on PPU data-1m-v1: refreshed, peak n/a (2026-11-24T23:01:34Z).
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 101,737 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,403 MB: OVER (889%); F16 4,457 MB: OVER (479%); F32 9,577 MB: OVER (223%); F64 24,937 MB: fits (86%); PPU 101,737 MB: fits (21%); F2-csv 2,403 MB: OVER (889%); F2-sql 2,403 MB: OVER (889%); F64-NE 24,937 MB: fits (86%); F64-NE-csv 24,937 MB: fits (86%); F64-NE-api 24,937 MB: fits (86%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            c22581d6-175d-489e-b120-eb36a486ebd1 TabularSequencePoint       2091.0     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1806.6    64.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1401.3    22.2       0
                           Sales Flat.Sales Flat              Process       1072.2    64.0       0
                           Sales Flat.Sales Flat             ReadData       1071.8    63.9 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        975.7    22.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        975.4    22.1 2349091
                           Sales Flat.Sales Flat           ExecuteSql        734.3     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        545.3     2.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        425.5     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        332.2     0.0       0
                   Customer Stats.Customer Stats              Process        213.1     2.6       0
```

## Log

```
2026-11-25T04:30:50Z run 20261125T042819Z-v99i-c166: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T04:31:00Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T04:31:02Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T04:31:29Z PPU: model size in memory before the refresh: 662.8 MB
2026-11-25T04:31:32Z PPU: trace started (full)
2026-11-25T04:31:32Z PPU: refresh started, request 5fff514a-e6dc-4bd4-8e51-fe50a0a486c7
2026-11-25T05:06:48Z PPU: refresh refreshed (Completed) 
2026-11-25T05:07:19Z PPU: trace captured 818 events: ProgressReportEnd 798, ExecutionMetrics 10, CommandEnd 10
2026-11-25T05:07:21Z PPU: model size in memory right after the refresh: 662.8 MB
```
