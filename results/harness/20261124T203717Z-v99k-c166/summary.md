# Harness run 20261124T203717Z-v99k-c166

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 975f1418-ef2a-46b3-8030-004f36b9ba6d
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 12,910 MB, Power Query 12,801 MB, duration 20 min, CPU 2,235 s, rows 22,085,043, model 185 MB (Backup step in XMLA trace)
- Refresh request 6f5f6ad2-f832-43a9-a9c8-685f5d99588f, 2026-11-24T20:40:22.437 to 2026-11-24T21:00:34.343, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99k-no-buffers on PPU data-1m-v1: refreshed, peak 13,049 MB (2026-11-20T17:59:35Z).
  - Peak change: -139 MB (-1.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 12,910 MB vs 604 MB (+12,306 MB), Power Query 12,801 MB vs 529 MB, model 185 MB vs 73 MB.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 102,167 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (456%); F16 4,887 MB: OVER (264%); F32 10,007 MB: OVER (129%); F64 25,367 MB: fits (51%); PPU 102,167 MB: fits (13%); F2-csv 2,833 MB: OVER (456%); F2-sql 2,833 MB: OVER (456%); F64-NE 25,367 MB: fits (51%); F64-NE-csv 25,367 MB: fits (51%); F64-NE-api 25,367 MB: fits (51%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  036d4881-e715-4a7c-9782-be79275ef5ac TabularSequencePoint       1195.1     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1160.2    24.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        819.1    24.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        818.9    24.4 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        341.0     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh        275.2     2.5       0
                         Customer Stats.Customer Stats           ExecuteSql        164.5     0.0       0
                         Customer Stats.Customer Stats              Process        110.6     2.4       0
                         Customer Stats.Customer Stats             ReadData        109.8     1.9  471482
                                                  <NA>               Commit         12.2     0.0    <NA>
                                Sales.Sales Line Label       TabularRefresh          5.8     5.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.0     1.8       0
```

## Log

```
2026-11-24T20:39:36Z run 20261124T203717Z-v99k-c166: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T20:39:48Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T20:39:50Z PPU: v99k-no-buffers is 036d4881-e715-4a7c-9782-be79275ef5ac, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T20:40:18Z PPU: model size in memory before the refresh: 232.6 MB
2026-11-24T20:40:22Z PPU: trace started (full)
2026-11-24T20:40:22Z PPU: refresh started, request 6f5f6ad2-f832-43a9-a9c8-685f5d99588f
2026-11-24T21:00:35Z PPU: refresh refreshed (Completed) 
2026-11-24T21:01:06Z PPU: trace captured 462 events: ProgressReportEnd 442, ExecutionMetrics 10, CommandEnd 10
2026-11-24T21:01:08Z PPU: model size in memory right after the refresh: 232.6 MB
```
