# Harness run 20261120T183912Z-v99q-5a05

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 265708cd-bddd-4680-a7fb-bfc7d121bec4
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 5,586 MB, Power Query 5,267 MB, duration 3 min, CPU 356 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request cfeec60b-c88b-441f-aa8e-649522a71b3e, 2026-11-20T18:40:13.86 to 2026-11-20T18:43:11.417, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99q-customer-stats on F64-NE-csv data-1m-v1.
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T18:32:14Z): peak 5,586 MB vs 609 MB (+4,977 MB), Power Query 5,267 MB vs 591 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (182%); F16 5,120 MB: OVER (109%); F32 10,240 MB: fits (55%); F64 25,600 MB: fits (22%); PPU 102,400 MB: fits (5%); F2-csv 3,066 MB: OVER (182%); F2-sql 3,066 MB: OVER (182%); F64-NE 25,600 MB: fits (22%); F64-NE-csv 25,600 MB: fits (22%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        167.3     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh        159.9     2.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        124.9    21.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        121.8    21.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        121.4    21.5 2349091
                         Customer Stats.Customer Stats           ExecuteSql         97.9     0.0       0
                         Customer Stats.Customer Stats              Process         62.0     2.2       0
                         Customer Stats.Customer Stats             ReadData         61.4     1.8  471482
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.1     1.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.0     9.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.8     6.8       0
                                Sales.Sales Line Label       TabularRefresh          5.5     5.3       0
```

## Log

```
2026-11-20T18:39:47Z run 20261120T183912Z-v99q-5a05: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T18:39:55Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T18:39:57Z F64-NE-csv: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T18:39:58Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T18:40:13Z F64-NE-csv: model size in memory before the refresh: 0.1 MB
2026-11-20T18:40:13Z F64-NE-csv: refresh started, request cfeec60b-c88b-441f-aa8e-649522a71b3e
2026-11-20T18:43:24Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T18:43:24Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T18:44:59Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T18:45:02Z F64-NE-csv: model size in memory right after the refresh: 162.1 MB
```
