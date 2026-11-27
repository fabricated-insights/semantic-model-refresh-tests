# Harness run 20261122T184736Z-v99g-6a54

- Task: refresh
- Variant: v99g-sales-copy
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"}
- Notebook run: 6f84818a-ce46-40cd-af2c-f2bab2c509aa
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 22,918 MB, Power Query 22,794 MB, duration 38 min, CPU 7,441 s, rows 38,422,496, model 536 MB (Backup step in XMLA trace)
- Refresh request 82b4bad4-ff25-418a-b623-b202c57d94d7, 2026-11-22T18:50:53.54 to 2026-11-22T19:28:47.813, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99g-sales-copy on PPU data-1m-v1: failed, peak 663 MB (2026-11-20T17:40:27Z).
  - Peak change: +22,255 MB (+3356.7%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 22,918 MB vs 604 MB (+22,314 MB), Power Query 22,794 MB vs 529 MB, model 536 MB vs 73 MB.
- Model size in memory when the full refresh started: 543 MB. The refresh may use the SKU maximum minus this: 101,857 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,523 MB: OVER (908%); F16 4,577 MB: OVER (501%); F32 9,697 MB: OVER (236%); F64 25,057 MB: fits (91%); PPU 101,857 MB: fits (23%); F2-csv 2,523 MB: OVER (908%); F2-sql 2,523 MB: OVER (908%); F64-NE 25,057 MB: fits (91%); F64-NE-csv 25,057 MB: fits (91%); F64-NE-api 25,057 MB: fits (91%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            0fc043ea-05ca-437e-b339-49dc7a786423 TabularSequencePoint       2258.9     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       2159.7    74.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1952.3    25.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1162.2    25.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1161.9    25.7 2349091
                           Sales Flat.Sales Flat              Process       1107.2    74.3       0
                           Sales Flat.Sales Flat             ReadData       1106.7    74.3 2349091
                           Sales Flat.Sales Flat           ExecuteSql       1052.3     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        790.0     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        591.9     2.7       0
                   Customer Stats.Customer Stats           ExecuteSql        315.4     0.0       0
                   Customer Stats.Customer Stats              Process        276.3     2.6       0
```

## Log

```
2026-11-22T18:50:05Z run 20261122T184736Z-v99g-6a54: variant=v99g-sales-copy data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3b2cde4184caf9bb97b3a5b28deb35dd70f232ef"} pipeline_run=6a543179-1304-4619-887b-beeeca1bf6cb
2026-11-22T18:50:15Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3b2cde4184caf9bb97b3a5b28deb35dd70f232ef has no changes for its items; no update needed
2026-11-22T18:50:23Z PPU: v99g-sales-copy is 0fc043ea-05ca-437e-b339-49dc7a786423, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T18:50:49Z PPU: model size in memory before the refresh: 542.7 MB
2026-11-22T18:50:53Z PPU: trace started (full)
2026-11-22T18:50:53Z PPU: refresh started, request 82b4bad4-ff25-418a-b623-b202c57d94d7
2026-11-22T19:29:09Z PPU: refresh refreshed (Completed) 
2026-11-22T19:29:40Z PPU: trace captured 846 events: ProgressReportEnd 799, ExecutionMetrics 36, CommandEnd 11
2026-11-22T19:29:42Z PPU: model size in memory right after the refresh: 662.8 MB
```
