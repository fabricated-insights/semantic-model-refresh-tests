# Harness run 20261122T210831Z-v99f-6a54

- Task: refresh
- Variant: v99f-calc-tables
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: 00775a6f-00b1-4bb0-86a3-d987114f28bc
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 23,156 MB, Power Query 23,013 MB, duration 28 min, CPU 5,451 s, rows 36,073,405, model 361 MB (Backup step in XMLA trace)
- Refresh request bc6516bb-6045-4b8f-9e9e-e0f976c0eaac, 2026-11-22T21:11:35.583 to 2026-11-22T21:39:55.69, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99f-calc-tables on PPU data-1m-v1: refreshed, peak 22,819 MB (2026-11-22T18:46:48Z).
  - Peak change: +337 MB (+1.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 23,156 MB vs 604 MB (+22,552 MB), Power Query 23,013 MB vs 529 MB, model 361 MB vs 73 MB.
- Model size in memory when the full refresh started: 386 MB. The refresh may use the SKU maximum minus this: 102,014 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,680 MB: OVER (864%); F16 4,734 MB: OVER (489%); F32 9,854 MB: OVER (235%); F64 25,214 MB: fits (92%); PPU 102,014 MB: fits (23%); F2-csv 2,680 MB: OVER (864%); F2-sql 2,680 MB: OVER (864%); F64-NE 25,214 MB: fits (92%); F64-NE-csv 25,214 MB: fits (92%); F64-NE-api 25,214 MB: fits (92%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            78a00a5c-5123-48ef-a449-f334f1e5852f TabularSequencePoint       1677.4     0.3       0
                           Sales Flat.Sales Flat       TabularRefresh       1582.7    80.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1368.6    24.1       0
                           Sales Flat.Sales Flat              Process        800.6    80.6       0
                           Sales Flat.Sales Flat             ReadData        800.2    80.5 2349091
                           Sales Flat.Sales Flat           ExecuteSql        782.0     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        715.4    24.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        715.2    24.0 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        653.1     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        540.6     2.6       0
                   Customer Stats.Customer Stats           ExecuteSql        322.5     0.0       0
                   Customer Stats.Customer Stats              Process        217.9     2.5       0
```

## Log

```
2026-11-22T21:10:45Z run 20261122T210831Z-v99f-6a54: variant=v99f-calc-tables data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T21:10:58Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T21:11:06Z PPU: v99f-calc-tables is 78a00a5c-5123-48ef-a449-f334f1e5852f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T21:11:32Z PPU: model size in memory before the refresh: 385.7 MB
2026-11-22T21:11:35Z PPU: trace started (full)
2026-11-22T21:11:35Z PPU: refresh started, request bc6516bb-6045-4b8f-9e9e-e0f976c0eaac
2026-11-22T21:40:20Z PPU: refresh refreshed (Completed) 
2026-11-22T21:40:51Z PPU: trace captured 686 events: ProgressReportEnd 665, ExecutionMetrics 11, CommandEnd 10
2026-11-22T21:40:52Z PPU: model size in memory right after the refresh: 491.7 MB
```
