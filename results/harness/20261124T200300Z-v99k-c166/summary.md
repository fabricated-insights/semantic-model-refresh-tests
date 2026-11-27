# Harness run 20261124T200300Z-v99k-c166

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: e45ec04d-6cc0-4fcd-a58c-0eacf572c754
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak 14,032 MB, Power Query 13,958 MB, duration 29 min, CPU 3,225 s, rows 22,085,043, model 185 MB (Backup step in XMLA trace)
- Refresh request dfe95b83-8fcc-4573-a13a-e13d3e3be523, 2026-11-24T20:06:13.87 to 2026-11-24T20:35:42.35, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v99k-no-buffers on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 102,167 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (495%); F16 4,887 MB: OVER (287%); F32 10,007 MB: OVER (140%); F64 25,367 MB: fits (55%); PPU 102,167 MB: fits (14%); F2-csv 2,833 MB: OVER (495%); F2-sql 2,833 MB: OVER (495%); F64-NE 25,367 MB: fits (55%); F64-NE-csv 25,367 MB: fits (55%); F64-NE-api 25,367 MB: fits (55%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            036d4881-e715-4a7c-9782-be79275ef5ac TabularSequencePoint       1752.2     0.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1737.2    24.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1373.3    24.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1373.0    24.2 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        363.8     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        294.0     2.4       0
                   Customer Stats.Customer Stats           ExecuteSql        184.3     0.0       0
                   Customer Stats.Customer Stats              Process        109.6     2.4       0
                   Customer Stats.Customer Stats             ReadData        109.1     2.0  471482
                                            <NA>               Commit         12.5     0.0    <NA>
                          Sales.Sales Line Label       TabularRefresh          5.9     5.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.5     7.5       0
```

## Log

```
2026-11-24T20:05:29Z run 20261124T200300Z-v99k-c166: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T20:05:39Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T20:05:40Z PPU: v99k-no-buffers is 036d4881-e715-4a7c-9782-be79275ef5ac, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T20:06:10Z PPU: model size in memory before the refresh: 232.6 MB
2026-11-24T20:06:13Z PPU: trace started (full)
2026-11-24T20:06:13Z PPU: refresh started, request dfe95b83-8fcc-4573-a13a-e13d3e3be523
2026-11-24T20:35:58Z PPU: refresh refreshed (Completed) 
2026-11-24T20:36:29Z PPU: trace captured 462 events: ProgressReportEnd 442, ExecutionMetrics 10, CommandEnd 10
2026-11-24T20:36:31Z PPU: model size in memory right after the refresh: 232.6 MB
```
