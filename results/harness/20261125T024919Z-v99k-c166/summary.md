# Harness run 20261125T024919Z-v99k-c166

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 5545a4fa-ae15-4cec-b57d-4dad16e1c9d7
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 12,897 MB, Power Query 12,785 MB, duration 7 min, CPU 600 s, rows 22,085,043, model 185 MB (Backup step in XMLA trace)
- Refresh request daf6c2f0-1693-45bc-8743-466373c48a58, 2026-11-25T02:50:33.2 to 2026-11-25T02:57:16.767, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99k-no-buffers on PPU data-1m-v1: refreshed, peak 14,032 MB (2026-11-24T20:36:29Z).
  - Peak change: -1,135 MB (-8.1%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 102,167 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (455%); F16 4,887 MB: OVER (264%); F32 10,007 MB: OVER (129%); F64 25,367 MB: fits (51%); PPU 102,167 MB: fits (13%); F2-csv 2,833 MB: OVER (455%); F2-sql 2,833 MB: OVER (455%); F64-NE 25,367 MB: fits (51%); F64-NE-csv 25,367 MB: fits (51%); F64-NE-api 25,367 MB: fits (51%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            036d4881-e715-4a7c-9782-be79275ef5ac TabularSequencePoint        390.6     0.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        369.0    21.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        217.4    21.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        217.2    21.6 2349091
                   Customer Stats.Customer Stats       TabularRefresh        157.8     2.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        151.5     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        110.1     0.0       0
                   Customer Stats.Customer Stats              Process         47.6     2.0       0
                   Customer Stats.Customer Stats             ReadData         47.2     1.7  471482
                                            <NA>               Commit         10.3     0.0    <NA>
                          Sales.Sales Line Label       TabularRefresh          4.9     4.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.8     6.8       0
```

## Log

```
2026-11-25T02:49:55Z run 20261125T024919Z-v99k-c166: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T02:50:07Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T02:50:09Z PPU: v99k-no-buffers is 036d4881-e715-4a7c-9782-be79275ef5ac, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T02:50:29Z PPU: model size in memory before the refresh: 232.6 MB
2026-11-25T02:50:33Z PPU: trace started (full)
2026-11-25T02:50:33Z PPU: refresh started, request daf6c2f0-1693-45bc-8743-466373c48a58
2026-11-25T02:57:44Z PPU: refresh refreshed (Completed) 
2026-11-25T02:58:15Z PPU: trace captured 462 events: ProgressReportEnd 442, ExecutionMetrics 10, CommandEnd 10
2026-11-25T02:58:16Z PPU: model size in memory right after the refresh: 232.6 MB
```
