# Harness run 20261125T113942Z-v99i-c166

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 4434db89-f32e-4160-8101-47bd55a76c1d
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 19,838 MB, Power Query 19,550 MB, duration 43 min, CPU 7,296 s, rows 38,422,496, model 534 MB (Backup step in XMLA trace)
- Refresh request f2494a6a-0491-4730-98af-6a033fb89381, 2026-11-25T11:42:40.02 to 2026-11-25T12:26:02.26, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on PPU data-1m-v1: refreshed, peak 21,353 MB (2026-11-25T05:07:20Z).
  - Peak change: -1,515 MB (-7.1%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 101,737 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,403 MB: OVER (825%); F16 4,457 MB: OVER (445%); F32 9,577 MB: OVER (207%); F64 24,937 MB: fits (80%); PPU 101,737 MB: fits (19%); F2-csv 2,403 MB: OVER (825%); F2-sql 2,403 MB: OVER (825%); F64-NE 24,937 MB: fits (80%); F64-NE-csv 24,937 MB: fits (80%); F64-NE-api 24,937 MB: fits (80%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            c22581d6-175d-489e-b120-eb36a486ebd1 TabularSequencePoint       2587.8     0.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       2363.7    29.4       0
                           Sales Flat.Sales Flat       TabularRefresh       1496.0    69.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1346.1    29.3       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1345.7    29.3 2349091
                           Sales Flat.Sales Flat           ExecuteSql       1217.4     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh       1044.1     3.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql       1017.5     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        775.1     0.0       0
                           Sales Flat.Sales Flat              Process        278.6    69.9       0
                           Sales Flat.Sales Flat             ReadData        277.9    69.8 2349091
                   Customer Stats.Customer Stats              Process        268.9     3.1       0
```

## Log

```
2026-11-25T11:41:54Z run 20261125T113942Z-v99i-c166: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T11:42:07Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T11:42:08Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T11:42:36Z PPU: model size in memory before the refresh: 662.8 MB
2026-11-25T11:42:39Z PPU: trace started (full)
2026-11-25T11:42:40Z PPU: refresh started, request f2494a6a-0491-4730-98af-6a033fb89381
2026-11-25T12:26:29Z PPU: refresh refreshed (Completed) 
2026-11-25T12:27:00Z PPU: trace captured 818 events: ProgressReportEnd 798, ExecutionMetrics 10, CommandEnd 10
2026-11-25T12:27:01Z PPU: model size in memory right after the refresh: 660.7 MB
```
