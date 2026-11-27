# Harness run 20261122T231212Z-v99j-6a54

- Task: refresh
- Variant: v99j-buffer-stg-customer
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: 421e5990-4a7e-45be-a223-7fb0e1c8869f
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 23,066 MB, Power Query 22,931 MB, duration 16 min, CPU 3,027 s, rows 38,422,496, model 536 MB (Backup step in XMLA trace)
- Refresh request 30170dea-9af0-4d1d-b917-3cac1de10e62, 2026-11-22T23:13:09.79 to 2026-11-22T23:29:12.753, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99j-buffer-stg-customer on PPU data-1m-v1: refreshed, peak 23,282 MB (2026-11-22T21:07:42Z).
  - Peak change: -216 MB (-0.9%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 23,066 MB vs 604 MB (+22,462 MB), Power Query 22,931 MB vs 529 MB, model 536 MB vs 73 MB.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 101,739 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (959%); F16 4,459 MB: OVER (517%); F32 9,579 MB: OVER (241%); F64 24,939 MB: fits (92%); PPU 101,739 MB: fits (23%); F2-csv 2,405 MB: OVER (959%); F2-sql 2,405 MB: OVER (959%); F64-NE 24,939 MB: fits (92%); F64-NE-csv 24,939 MB: fits (92%); F64-NE-api 24,939 MB: fits (92%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            69bc2532-0803-4ff1-841a-d6893208f449 TabularSequencePoint        948.0     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh        879.1    77.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        859.2    25.6       0
                           Sales Flat.Sales Flat           ExecuteSql        601.4     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        432.7    25.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        432.5    25.5 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        426.5     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        424.6     2.4       0
                           Sales Flat.Sales Flat              Process        277.6    77.6       0
                           Sales Flat.Sales Flat             ReadData        277.0    77.6 2349091
                   Customer Stats.Customer Stats           ExecuteSql        239.5     0.0       0
                   Customer Stats.Customer Stats              Process        185.0     2.4       0
```

## Log

```
2026-11-22T23:12:36Z run 20261122T231212Z-v99j-6a54: variant=v99j-buffer-stg-customer data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T23:12:46Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T23:12:47Z PPU: v99j-buffer-stg-customer is 69bc2532-0803-4ff1-841a-d6893208f449, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T23:13:06Z PPU: model size in memory before the refresh: 660.7 MB
2026-11-22T23:13:09Z PPU: trace started (full)
2026-11-22T23:13:09Z PPU: refresh started, request 30170dea-9af0-4d1d-b917-3cac1de10e62
2026-11-22T23:29:22Z PPU: refresh refreshed (Completed) 
2026-11-22T23:29:53Z PPU: trace captured 818 events: ProgressReportEnd 798, ExecutionMetrics 10, CommandEnd 10
2026-11-22T23:29:54Z PPU: model size in memory right after the refresh: 662.8 MB
```
