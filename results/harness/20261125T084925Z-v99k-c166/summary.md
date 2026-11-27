# Harness run 20261125T084925Z-v99k-c166

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 9fd3015d-c699-47f6-9e2a-e001c46193cc
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 8,169 MB, Power Query 7,891 MB, duration 32 min, CPU 2,695 s, rows 22,085,043, model 185 MB (Backup step in XMLA trace)
- Refresh request c0098723-1189-45b2-84fe-102a725aca9c, 2026-11-25T08:52:45.03 to 2026-11-25T09:25:18.26, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99k-no-buffers on PPU data-1m-v1: refreshed, peak 8,148 MB (2026-11-25T02:48:28Z).
  - Peak change: +21 MB (+0.3%).
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 198 MB. The refresh may use the SKU maximum minus this: 102,202 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,868 MB: OVER (285%); F16 4,922 MB: OVER (166%); F32 10,042 MB: fits (81%); F64 25,402 MB: fits (32%); PPU 102,202 MB: fits (8%); F2-csv 2,868 MB: OVER (285%); F2-sql 2,868 MB: OVER (285%); F64-NE 25,402 MB: fits (32%); F64-NE-csv 25,402 MB: fits (32%); F64-NE-api 25,402 MB: fits (32%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            036d4881-e715-4a7c-9782-be79275ef5ac TabularSequencePoint       1935.8     0.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1693.6    28.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1410.7    28.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1410.4    28.0 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        282.9     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        209.5     2.5       0
                   Customer Stats.Customer Stats           ExecuteSql        160.2     0.0       0
                   Customer Stats.Customer Stats              Process         49.3     2.4       0
                   Customer Stats.Customer Stats             ReadData         48.7     2.0  471482
                                            <NA>               Commit         14.1     0.0    <NA>
                          Sales.Sales Line Label       TabularRefresh          6.0     5.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.3     7.0       0
```

## Log

```
2026-11-25T08:51:56Z run 20261125T084925Z-v99k-c166: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T08:52:03Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T08:52:08Z PPU: v99k-no-buffers is 036d4881-e715-4a7c-9782-be79275ef5ac, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T08:52:41Z PPU: model size in memory before the refresh: 197.8 MB
2026-11-25T08:52:44Z PPU: trace started (full)
2026-11-25T08:52:45Z PPU: refresh started, request c0098723-1189-45b2-84fe-102a725aca9c
2026-11-25T09:25:32Z PPU: refresh refreshed (Completed) 
2026-11-25T09:26:03Z PPU: trace captured 463 events: ProgressReportEnd 442, ExecutionMetrics 11, CommandEnd 10
2026-11-25T09:26:04Z PPU: model size in memory right after the refresh: 232.6 MB
```
