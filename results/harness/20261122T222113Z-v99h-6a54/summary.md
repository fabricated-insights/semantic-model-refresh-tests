# Harness run 20261122T222113Z-v99h-6a54

- Task: refresh
- Variant: v99h-staging-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: cf9ef631-f078-4d1e-8281-1955fc072874
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 25,838 MB, Power Query 25,704 MB, duration 20 min, CPU 4,184 s, rows 38,422,496, model 534 MB (Backup step in XMLA trace)
- Refresh request 71b1988b-011a-4404-afef-da4bd3593fd9, 2026-11-22T22:24:11.303 to 2026-11-22T22:44:29.07, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99h-staging-buffers on PPU data-1m-v1: refreshed, peak 26,124 MB (2026-11-22T20:07:40Z).
  - Peak change: -286 MB (-1.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 25,838 MB vs 604 MB (+25,234 MB), Power Query 25,704 MB vs 529 MB, model 534 MB vs 73 MB.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 101,737 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,403 MB: OVER (1075%); F16 4,457 MB: OVER (580%); F32 9,577 MB: OVER (270%); F64 24,937 MB: OVER (104%); PPU 101,737 MB: fits (25%); F2-csv 2,403 MB: OVER (1075%); F2-sql 2,403 MB: OVER (1075%); F64-NE 24,937 MB: OVER (104%); F64-NE-csv 24,937 MB: OVER (104%); F64-NE-api 24,937 MB: OVER (104%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            fceac6f8-d619-41bc-83ea-24304ed40142 TabularSequencePoint       1202.5     0.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1140.2    23.7       0
                           Sales Flat.Sales Flat       TabularRefresh       1133.5    75.2       0
                           Sales Flat.Sales Flat           ExecuteSql        846.7     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        694.1     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        642.3     2.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        446.0    23.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        445.7    23.6 2349091
                   Customer Stats.Customer Stats           ExecuteSql        418.1     0.0       0
                           Sales Flat.Sales Flat              Process        286.7    75.1       0
                           Sales Flat.Sales Flat             ReadData        286.0    75.0 2349091
                   Customer Stats.Customer Stats              Process        224.1     2.5       0
```

## Log

```
2026-11-22T22:23:30Z run 20261122T222113Z-v99h-6a54: variant=v99h-staging-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T22:23:41Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T22:23:42Z PPU: v99h-staging-buffers is fceac6f8-d619-41bc-83ea-24304ed40142, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T22:24:07Z PPU: model size in memory before the refresh: 662.8 MB
2026-11-22T22:24:11Z PPU: trace started (full)
2026-11-22T22:24:11Z PPU: refresh started, request 71b1988b-011a-4404-afef-da4bd3593fd9
2026-11-22T22:44:54Z PPU: refresh refreshed (Completed) 
2026-11-22T22:45:25Z PPU: trace captured 819 events: ProgressReportEnd 798, ExecutionMetrics 11, CommandEnd 10
2026-11-22T22:45:27Z PPU: model size in memory right after the refresh: 660.7 MB
```
