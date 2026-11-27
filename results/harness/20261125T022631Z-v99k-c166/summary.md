# Harness run 20261125T022631Z-v99k-c166

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: a12a16dc-34fb-42ce-92f8-41bfe2dc1140
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 8,148 MB, Power Query 7,875 MB, duration 20 min, CPU 1,759 s, rows 22,085,043, model 185 MB (Backup step in XMLA trace)
- Refresh request 909813c5-12d1-44ba-9e64-70ed8286a815, 2026-11-25T02:27:44.137 to 2026-11-25T02:47:44.007, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99k-no-buffers on PPU data-1m-v1: refreshed, peak 8,485 MB (2026-11-24T20:02:15Z).
  - Peak change: -337 MB (-4.0%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 198 MB. The refresh may use the SKU maximum minus this: 102,202 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,868 MB: OVER (284%); F16 4,922 MB: OVER (166%); F32 10,042 MB: fits (81%); F64 25,402 MB: fits (32%); PPU 102,202 MB: fits (8%); F2-csv 2,868 MB: OVER (284%); F2-sql 2,868 MB: OVER (284%); F64-NE 25,402 MB: fits (32%); F64-NE-csv 25,402 MB: fits (32%); F64-NE-api 25,402 MB: fits (32%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            036d4881-e715-4a7c-9782-be79275ef5ac TabularSequencePoint       1184.7     0.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        990.4    21.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        790.0    21.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        789.8    21.4 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        200.3     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        165.3     2.2       0
                   Customer Stats.Customer Stats           ExecuteSql        119.5     0.0       0
                   Customer Stats.Customer Stats              Process         45.7     2.2       0
                   Customer Stats.Customer Stats             ReadData         45.2     1.8  471482
                                            <NA>               Commit         10.5     0.0    <NA>
                          Sales.Sales Line Label       TabularRefresh          4.9     4.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.2     6.5       0
```

## Log

```
2026-11-25T02:27:06Z run 20261125T022631Z-v99k-c166: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T02:27:14Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T02:27:18Z PPU: v99k-no-buffers is 036d4881-e715-4a7c-9782-be79275ef5ac, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T02:27:40Z PPU: model size in memory before the refresh: 197.8 MB
2026-11-25T02:27:44Z PPU: trace started (full)
2026-11-25T02:27:44Z PPU: refresh started, request 909813c5-12d1-44ba-9e64-70ed8286a815
2026-11-25T02:47:57Z PPU: refresh refreshed (Completed) 
2026-11-25T02:48:28Z PPU: trace captured 474 events: ProgressReportEnd 442, ExecutionMetrics 22, CommandEnd 10
2026-11-25T02:48:30Z PPU: model size in memory right after the refresh: 232.6 MB
```
