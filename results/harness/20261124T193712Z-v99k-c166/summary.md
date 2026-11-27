# Harness run 20261124T193712Z-v99k-c166

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 570f899c-e5ec-4ba1-b2d7-e65abf2297bc
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 8,485 MB, Power Query 8,110 MB, duration 20 min, CPU 1,556 s, rows 22,085,043, model 185 MB (Backup step in XMLA trace)
- Refresh request 6562b007-e524-487d-9ee9-435b3488f430, 2026-11-24T19:41:30.833 to 2026-11-24T20:01:32.63, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v99k-no-buffers on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 198 MB. The refresh may use the SKU maximum minus this: 102,202 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,868 MB: OVER (296%); F16 4,922 MB: OVER (172%); F32 10,042 MB: fits (84%); F64 25,402 MB: fits (33%); PPU 102,202 MB: fits (8%); F2-csv 2,868 MB: OVER (296%); F2-sql 2,868 MB: OVER (296%); F64-NE 25,402 MB: fits (33%); F64-NE-csv 25,402 MB: fits (33%); F64-NE-api 25,402 MB: fits (33%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  036d4881-e715-4a7c-9782-be79275ef5ac TabularSequencePoint       1187.5     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        862.2    23.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        680.6    23.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        680.3    23.4 2349091
                         Customer Stats.Customer Stats       TabularRefresh        291.8     2.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        181.5     0.0       0
                         Customer Stats.Customer Stats           ExecuteSql        175.6     0.0       0
                         Customer Stats.Customer Stats              Process        116.2     2.3       0
                         Customer Stats.Customer Stats             ReadData        115.7     2.0  471482
                                                  <NA>               Commit         12.1     0.0    <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.3     8.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.1     1.7       0
```

## Log

```
2026-11-24T19:40:41Z run 20261124T193712Z-v99k-c166: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T19:40:48Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T19:40:53Z PPU: v99k-no-buffers is 036d4881-e715-4a7c-9782-be79275ef5ac, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T19:41:27Z PPU: model size in memory before the refresh: 197.8 MB
2026-11-24T19:41:30Z PPU: trace started (full)
2026-11-24T19:41:30Z PPU: refresh started, request 6562b007-e524-487d-9ee9-435b3488f430
2026-11-24T20:01:44Z PPU: refresh refreshed (Completed) 
2026-11-24T20:02:15Z PPU: trace captured 489 events: ProgressReportEnd 443, ExecutionMetrics 35, CommandEnd 11
2026-11-24T20:02:16Z PPU: model size in memory right after the refresh: 232.6 MB
```
