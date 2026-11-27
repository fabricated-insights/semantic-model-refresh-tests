# Harness run 20261125T092648Z-v99k-c166

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 7071d7c2-cfc6-4a1f-b065-91c8b21dcb9b
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 12,731 MB, Power Query 12,680 MB, duration 23 min, CPU 2,372 s, rows 22,085,043, model 185 MB (Backup step in XMLA trace)
- Refresh request 9e9ff24c-a73a-44ca-83c0-9ebba889ab5c, 2026-11-25T09:28:21.183 to 2026-11-25T09:51:19.237, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99k-no-buffers on PPU data-1m-v1: refreshed, peak 12,897 MB (2026-11-25T02:58:15Z).
  - Peak change: -166 MB (-1.3%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 102,167 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (449%); F16 4,887 MB: OVER (260%); F32 10,007 MB: OVER (127%); F64 25,367 MB: fits (50%); PPU 102,167 MB: fits (12%); F2-csv 2,833 MB: OVER (449%); F2-sql 2,833 MB: OVER (449%); F64-NE 25,367 MB: fits (50%); F64-NE-csv 25,367 MB: fits (50%); F64-NE-api 25,367 MB: fits (50%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  036d4881-e715-4a7c-9782-be79275ef5ac TabularSequencePoint       1364.2     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1347.0    28.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        692.2     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh        683.8     3.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        654.6    28.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        654.4    28.4 2349091
                         Customer Stats.Customer Stats           ExecuteSql        367.4     0.0       0
                         Customer Stats.Customer Stats              Process        316.4     3.0       0
                         Customer Stats.Customer Stats             ReadData        315.8     2.5  471482
                                                  <NA>               Commit         10.9     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.2     2.0       0
                                Sales.Sales Line Label       TabularRefresh          5.6     5.3       0
```

## Log

```
2026-11-25T09:27:37Z run 20261125T092648Z-v99k-c166: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T09:27:49Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T09:27:51Z PPU: v99k-no-buffers is 036d4881-e715-4a7c-9782-be79275ef5ac, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T09:28:17Z PPU: model size in memory before the refresh: 232.6 MB
2026-11-25T09:28:21Z PPU: trace started (full)
2026-11-25T09:28:21Z PPU: refresh started, request 9e9ff24c-a73a-44ca-83c0-9ebba889ab5c
2026-11-25T09:51:35Z PPU: refresh refreshed (Completed) 
2026-11-25T09:52:06Z PPU: trace captured 462 events: ProgressReportEnd 442, ExecutionMetrics 10, CommandEnd 10
2026-11-25T09:52:08Z PPU: model size in memory right after the refresh: 232.6 MB
```
