# Harness run 20261125T095237Z-v99k-c166

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 9439de93-996d-4a54-b8ec-dbcb12573407
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 12,905 MB, Power Query 12,783 MB, duration 25 min, CPU 2,473 s, rows 22,085,043, model 185 MB (Backup step in XMLA trace)
- Refresh request 900cd592-bf38-4c74-b6b3-8f65cee80b8d, 2026-11-25T09:53:55.323 to 2026-11-25T10:19:08.587, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99k-no-buffers on PPU data-1m-v1: refreshed, peak 12,975 MB (2026-11-25T03:24:58Z).
  - Peak change: -70 MB (-0.5%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 12,905 MB vs 604 MB (+12,301 MB), Power Query 12,783 MB vs 529 MB, model 185 MB vs 73 MB.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 102,167 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (455%); F16 4,887 MB: OVER (264%); F32 10,007 MB: OVER (129%); F64 25,367 MB: fits (51%); PPU 102,167 MB: fits (13%); F2-csv 2,833 MB: OVER (455%); F2-sql 2,833 MB: OVER (455%); F64-NE 25,367 MB: fits (51%); F64-NE-csv 25,367 MB: fits (51%); F64-NE-api 25,367 MB: fits (51%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  036d4881-e715-4a7c-9782-be79275ef5ac TabularSequencePoint       1498.2     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1485.1    28.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1208.0    28.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1207.8    28.0 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        277.0     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh        241.4     2.3       0
                         Customer Stats.Customer Stats           ExecuteSql        158.1     0.0       0
                         Customer Stats.Customer Stats              Process         83.2     2.2       0
                         Customer Stats.Customer Stats             ReadData         82.7     1.9  471482
                                                  <NA>               Commit         12.1     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.3     1.7       0
                                Sales.Sales Line Label       TabularRefresh          6.3     6.0       0
```

## Log

```
2026-11-25T09:53:15Z run 20261125T095237Z-v99k-c166: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T09:53:25Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T09:53:26Z PPU: v99k-no-buffers is 036d4881-e715-4a7c-9782-be79275ef5ac, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T09:53:51Z PPU: model size in memory before the refresh: 232.6 MB
2026-11-25T09:53:55Z PPU: trace started (full)
2026-11-25T09:53:55Z PPU: refresh started, request 900cd592-bf38-4c74-b6b3-8f65cee80b8d
2026-11-25T10:19:09Z PPU: refresh refreshed (Completed) 
2026-11-25T10:20:04Z PPU: trace captured 462 events: ProgressReportEnd 442, ExecutionMetrics 10, CommandEnd 10
2026-11-25T10:20:05Z PPU: model size in memory right after the refresh: 232.6 MB
```
