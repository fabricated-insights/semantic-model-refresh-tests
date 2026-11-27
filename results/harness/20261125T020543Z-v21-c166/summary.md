# Harness run 20261125T020543Z-v21-c166

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 893f0c72-a445-4b1c-9b86-14766b1c9abc
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 3,501 MB, Power Query 3,348 MB, duration 3 min, CPU 243 s, rows 3,032,622, model 85 MB (Backup step in XMLA trace)
- Refresh request ee5317bd-5d6c-4ea1-b6a1-4f0f85d0335a, 2026-11-25T02:08:46.723 to 2026-11-25T02:12:02.92, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v21-pq-group-by on PPU data-1m-v1: refreshed, peak 3,413 MB (2026-11-24T19:24:25Z).
  - Peak change: +88 MB (+2.6%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 102,308 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (118%); F16 5,028 MB: fits (70%); F32 10,148 MB: fits (34%); F64 25,508 MB: fits (14%); PPU 102,308 MB: fits (3%); F2-csv 2,974 MB: OVER (118%); F2-sql 2,974 MB: OVER (118%); F64-NE 25,508 MB: fits (14%); F64-NE-csv 25,508 MB: fits (14%); F64-NE-api 25,508 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  b551b92f-7694-4efc-9e6f-4c13eaec6dcf TabularSequencePoint        186.3     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        118.5     2.4       0
                         Customer Stats.Customer Stats           ExecuteSql         99.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         57.6    19.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.0    19.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         55.2    19.3 2349091
                         Customer Stats.Customer Stats              Process         19.3     2.3       0
                         Customer Stats.Customer Stats             ReadData         18.7     1.9  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.0    12.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.8    10.7       0
                                                  <NA>               Commit          6.7     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.6     1.7       0
```

## Log

```
2026-11-25T02:07:59Z run 20261125T020543Z-v21-c166: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T02:08:09Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T02:08:12Z PPU: v21-pq-group-by is b551b92f-7694-4efc-9e6f-4c13eaec6dcf, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T02:08:43Z PPU: model size in memory before the refresh: 92.1 MB
2026-11-25T02:08:46Z PPU: trace started (full)
2026-11-25T02:08:46Z PPU: refresh started, request ee5317bd-5d6c-4ea1-b6a1-4f0f85d0335a
2026-11-25T02:12:27Z PPU: refresh refreshed (Completed) 
2026-11-25T02:12:58Z PPU: trace captured 286 events: ProgressReportEnd 254, ExecutionMetrics 22, CommandEnd 10
2026-11-25T02:12:59Z PPU: model size in memory right after the refresh: 118.6 MB
```
