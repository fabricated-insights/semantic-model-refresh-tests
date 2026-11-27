# Harness run 20261125T122741Z-v99i-c166

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: e04df272-9fec-4bbb-a2f2-fed0b50e1171
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 25,855 MB, Power Query 25,662 MB, duration 21 min, CPU 4,248 s, rows 38,422,496, model 536 MB (Backup step in XMLA trace)
- Refresh request 11c494a9-fbaa-4d7d-ba02-cc63b0807884, 2026-11-25T12:29:06.207 to 2026-11-25T12:49:59.907, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on PPU data-1m-v1: refreshed, peak 25,889 MB (2026-11-25T05:52:16Z).
  - Peak change: -34 MB (-0.1%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 25,855 MB vs 604 MB (+25,251 MB), Power Query 25,662 MB vs 529 MB, model 536 MB vs 73 MB.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 101,739 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (1075%); F16 4,459 MB: OVER (580%); F32 9,579 MB: OVER (270%); F64 24,939 MB: OVER (104%); PPU 101,739 MB: fits (25%); F2-csv 2,405 MB: OVER (1075%); F2-sql 2,405 MB: OVER (1075%); F64-NE 24,939 MB: OVER (104%); F64-NE-csv 24,939 MB: OVER (104%); F64-NE-api 24,939 MB: OVER (104%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            c22581d6-175d-489e-b120-eb36a486ebd1 TabularSequencePoint       1235.7     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1218.4    74.3       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1165.1    23.8       0
                           Sales Flat.Sales Flat           ExecuteSql        842.5     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        656.0    23.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        655.7    23.8 2349091
                   Customer Stats.Customer Stats       TabularRefresh        565.1     2.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        509.1     0.0       0
                           Sales Flat.Sales Flat              Process        375.8    74.3       0
                           Sales Flat.Sales Flat             ReadData        375.0    74.2 2349091
                   Customer Stats.Customer Stats           ExecuteSql        340.9     0.0       0
                   Customer Stats.Customer Stats              Process        224.1     2.6       0
```

## Log

```
2026-11-25T12:28:22Z run 20261125T122741Z-v99i-c166: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T12:28:33Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T12:28:35Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T12:29:02Z PPU: model size in memory before the refresh: 660.7 MB
2026-11-25T12:29:06Z PPU: trace started (full)
2026-11-25T12:29:06Z PPU: refresh started, request 11c494a9-fbaa-4d7d-ba02-cc63b0807884
2026-11-25T12:50:20Z PPU: refresh refreshed (Completed) 
2026-11-25T12:50:51Z PPU: trace captured 818 events: ProgressReportEnd 798, ExecutionMetrics 10, CommandEnd 10
2026-11-25T12:50:53Z PPU: model size in memory right after the refresh: 662.8 MB
```
