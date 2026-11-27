# Harness run 20261125T082920Z-v21-c166

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: f517c034-9bd3-4122-a6ba-46535864907f
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 3,395 MB, Power Query 3,243 MB, duration 3 min, CPU 209 s, rows 3,032,622, model 85 MB (Backup step in XMLA trace)
- Refresh request 85c14d9d-4395-4a6f-a3a5-b27e89b84eb0, 2026-11-25T08:32:26.243 to 2026-11-25T08:35:26.237, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v21-pq-group-by on PPU data-1m-v1: refreshed, peak 3,501 MB (2026-11-25T02:12:58Z).
  - Peak change: -106 MB (-3.0%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 102,308 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (114%); F16 5,028 MB: fits (68%); F32 10,148 MB: fits (33%); F64 25,508 MB: fits (13%); PPU 102,308 MB: fits (3%); F2-csv 2,974 MB: OVER (114%); F2-sql 2,974 MB: OVER (114%); F64-NE 25,508 MB: fits (13%); F64-NE-csv 25,508 MB: fits (13%); F64-NE-api 25,508 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  b551b92f-7694-4efc-9e6f-4c13eaec6dcf TabularSequencePoint        171.9     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh         95.5     2.4       0
                         Customer Stats.Customer Stats           ExecuteSql         81.3     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         66.0    20.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         65.1    20.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         64.7    20.7 2349091
                         Customer Stats.Customer Stats              Process         14.2     2.3       0
                         Customer Stats.Customer Stats             ReadData         13.6     1.9  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.1    11.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.9     9.8       0
                                                  <NA>               Commit          5.5     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.0     1.8       0
```

## Log

```
2026-11-25T08:31:33Z run 20261125T082920Z-v21-c166: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T08:31:47Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T08:31:51Z PPU: v21-pq-group-by is b551b92f-7694-4efc-9e6f-4c13eaec6dcf, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T08:32:22Z PPU: model size in memory before the refresh: 92.1 MB
2026-11-25T08:32:26Z PPU: trace started (full)
2026-11-25T08:32:26Z PPU: refresh started, request 85c14d9d-4395-4a6f-a3a5-b27e89b84eb0
2026-11-25T08:35:37Z PPU: refresh refreshed (Completed) 
2026-11-25T08:36:08Z PPU: trace captured 274 events: ProgressReportEnd 254, ExecutionMetrics 10, CommandEnd 10
2026-11-25T08:36:08Z PPU: model size in memory right after the refresh: 118.6 MB
```
