# Harness run 20261122T112914Z-v99-d03e

- Task: refresh
- Variant: v99-kitchen-sink
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"}
- Notebook run: 5839db64-6faa-41b0-85e5-659534002ce4
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 25,952 MB, Power Query 25,837 MB, duration 22 min, CPU 4,605 s, rows 40,515,912, model 622 MB (Backup step in XMLA trace)
- Refresh request a998b1f4-844a-4dc7-92a7-50327b5784e6, 2026-11-22T11:32:59.78 to 2026-11-22T11:55:18.4, workspace at 8b845aa, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99-kitchen-sink on PPU data-1m-v1: failed, peak 14,648 MB (2026-11-20T16:18:00Z).
  - Peak change: +11,304 MB (+77.2%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 25,952 MB vs 604 MB (+25,348 MB), Power Query 25,837 MB vs 529 MB, model 622 MB vs 73 MB.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: OVER (1064%); F16 4,494 MB: OVER (578%); F32 9,614 MB: OVER (270%); F64 24,974 MB: OVER (104%); PPU 101,774 MB: fits (25%); F2-csv 2,440 MB: OVER (1064%); F2-sql 2,440 MB: OVER (1064%); F64-NE 24,974 MB: OVER (104%); F64-NE-csv 24,974 MB: OVER (104%); F64-NE-api 24,974 MB: OVER (104%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            67527e72-ce42-4278-b95a-711034a934b6 TabularSequencePoint       1321.9     0.4       0
                           Sales Flat.Sales Flat       TabularRefresh       1266.5    70.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1232.2    24.8       0
                           Sales Flat.Sales Flat           ExecuteSql        899.2     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        653.5     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        613.9     3.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        578.6    24.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        578.3    24.7 2349091
                   Customer Stats.Customer Stats           ExecuteSql        387.8     0.0       0
                           Sales Flat.Sales Flat              Process        367.2    70.5       0
                           Sales Flat.Sales Flat             ReadData        366.6    70.5 2349091
                   Customer Stats.Customer Stats              Process        226.0     3.5       0
```

## Log

```
2026-11-22T11:32:07Z run 20261122T112914Z-v99-d03e: variant=v99-kitchen-sink data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"} pipeline_run=d03ebe4c-5e34-468a-95cc-210073f03fa3
2026-11-22T11:32:17Z PPU: workspace at 8b845aa52fcb3973f24a903d2824869c65e9e75b, remote 3f3664b0c9f3f69adfe71227615b57f4f9e5871a has no changes for its items; no update needed
2026-11-22T11:32:26Z PPU: v99-kitchen-sink is 67527e72-ce42-4278-b95a-711034a934b6, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T11:32:56Z PPU: model size in memory before the refresh: 626.4 MB
2026-11-22T11:32:59Z PPU: trace started (full)
2026-11-22T11:32:59Z PPU: refresh started, request a998b1f4-844a-4dc7-92a7-50327b5784e6
2026-11-22T11:55:43Z PPU: refresh refreshed (Completed) 
2026-11-22T11:56:14Z PPU: trace captured 773 events: ProgressReportEnd 726, ExecutionMetrics 36, CommandEnd 11
2026-11-22T11:56:15Z PPU: model size in memory right after the refresh: 746.5 MB
```
