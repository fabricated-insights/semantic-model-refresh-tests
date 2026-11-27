# Harness run 20261122T193027Z-v99h-6a54

- Task: refresh
- Variant: v99h-staging-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: fb65a0f4-b403-46fa-ab7e-ad4d3039d2f8
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 26,124 MB, Power Query 26,000 MB, duration 33 min, CPU 6,611 s, rows 38,422,496, model 536 MB (Backup step in XMLA trace)
- Refresh request ec19b8e8-00ee-40c4-aaf0-bf8f4f7b993d, 2026-11-22T19:33:53.533 to 2026-11-22T20:06:52.353, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99h-staging-buffers on PPU data-1m-v1: failed, peak 14,272 MB (2026-11-20T17:43:26Z).
  - Peak change: +11,852 MB (+83.0%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 26,124 MB vs 604 MB (+25,520 MB), Power Query 26,000 MB vs 529 MB, model 536 MB vs 73 MB.
- Model size in memory when the full refresh started: 543 MB. The refresh may use the SKU maximum minus this: 101,857 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,523 MB: OVER (1035%); F16 4,577 MB: OVER (571%); F32 9,697 MB: OVER (269%); F64 25,057 MB: OVER (104%); PPU 101,857 MB: fits (26%); F2-csv 2,523 MB: OVER (1035%); F2-sql 2,523 MB: OVER (1035%); F64-NE 25,057 MB: OVER (104%); F64-NE-csv 25,057 MB: OVER (104%); F64-NE-api 25,057 MB: OVER (104%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            fceac6f8-d619-41bc-83ea-24304ed40142 TabularSequencePoint       1966.7     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1867.1    67.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1639.4    23.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1039.3    23.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1039.0    23.4 2349091
                           Sales Flat.Sales Flat              Process        981.3    66.9       0
                           Sales Flat.Sales Flat             ReadData        980.6    66.9 2349091
                           Sales Flat.Sales Flat           ExecuteSql        885.8     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        600.0     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        569.0     2.8       0
                   Customer Stats.Customer Stats           ExecuteSql        349.2     0.0       0
                   Customer Stats.Customer Stats              Process        219.7     2.8       0
```

## Log

```
2026-11-22T19:33:03Z run 20261122T193027Z-v99h-6a54: variant=v99h-staging-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T19:33:13Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T19:33:21Z PPU: v99h-staging-buffers is fceac6f8-d619-41bc-83ea-24304ed40142, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T19:33:50Z PPU: model size in memory before the refresh: 542.7 MB
2026-11-22T19:33:53Z PPU: trace started (full)
2026-11-22T19:33:53Z PPU: refresh started, request ec19b8e8-00ee-40c4-aaf0-bf8f4f7b993d
2026-11-22T20:07:09Z PPU: refresh refreshed (Completed) 
2026-11-22T20:07:39Z PPU: trace captured 846 events: ProgressReportEnd 799, ExecutionMetrics 36, CommandEnd 11
2026-11-22T20:07:41Z PPU: model size in memory right after the refresh: 662.8 MB
```
