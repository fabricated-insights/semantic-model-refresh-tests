# Harness run 20261125T025903Z-v99k-c166

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 220db3e7-2e20-4588-bc96-37e1434f74da
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 12,975 MB, Power Query 12,852 MB, duration 22 min, CPU 2,236 s, rows 22,085,043, model 185 MB (Backup step in XMLA trace)
- Refresh request bbc67252-27e7-4033-94b9-2a093de9e689, 2026-11-25T03:02:13.67 to 2026-11-25T03:24:03.71, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99k-no-buffers on PPU data-1m-v1: refreshed, peak 12,910 MB (2026-11-24T21:01:06Z).
  - Peak change: +65 MB (+0.5%).
- Against v00-baseline on PPU data-1m-v1 (2026-11-20T13:40:11Z): peak 12,975 MB vs 604 MB (+12,371 MB), Power Query 12,852 MB vs 529 MB, model 185 MB vs 73 MB.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 102,167 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (458%); F16 4,887 MB: OVER (265%); F32 10,007 MB: OVER (130%); F64 25,367 MB: fits (51%); PPU 102,167 MB: fits (13%); F2-csv 2,833 MB: OVER (458%); F2-sql 2,833 MB: OVER (458%); F64-NE 25,367 MB: fits (51%); F64-NE-csv 25,367 MB: fits (51%); F64-NE-api 25,367 MB: fits (51%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  036d4881-e715-4a7c-9782-be79275ef5ac TabularSequencePoint       1295.6     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1284.1    22.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1023.4    22.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1023.1    22.8 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        260.7     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh        220.7     2.3       0
                         Customer Stats.Customer Stats           ExecuteSql        142.0     0.0       0
                         Customer Stats.Customer Stats              Process         78.7     2.3       0
                         Customer Stats.Customer Stats             ReadData         78.2     1.9  471482
                                                  <NA>               Commit         10.7     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.3     1.6       0
                                Sales.Sales Line Label       TabularRefresh          4.9     4.7       0
```

## Log

```
2026-11-25T03:01:21Z run 20261125T025903Z-v99k-c166: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T03:01:32Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T03:01:33Z PPU: v99k-no-buffers is 036d4881-e715-4a7c-9782-be79275ef5ac, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T03:02:10Z PPU: model size in memory before the refresh: 232.6 MB
2026-11-25T03:02:13Z PPU: trace started (full)
2026-11-25T03:02:13Z PPU: refresh started, request bbc67252-27e7-4033-94b9-2a093de9e689
2026-11-25T03:24:27Z PPU: refresh refreshed (Completed) 
2026-11-25T03:24:58Z PPU: trace captured 461 events: ProgressReportEnd 442, CommandEnd 10, ExecutionMetrics 9
2026-11-25T03:25:00Z PPU: model size in memory right after the refresh: 232.6 MB
```
