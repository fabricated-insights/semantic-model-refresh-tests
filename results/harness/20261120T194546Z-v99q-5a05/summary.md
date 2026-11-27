# Harness run 20261120T194546Z-v99q-5a05

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 588013b4-f51e-4766-9f97-17a239d412e9
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 5,552 MB, Power Query 5,223 MB, duration 4 min, CPU 483 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 33a94783-feb0-46a9-a95d-f225d563eff3, 2026-11-20T19:48:38.193 to 2026-11-20T19:52:40.94, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-csv data-1m-v1: refreshed, peak 5,586 MB (2026-11-20T18:45:01Z).
  - Peak change: -34 MB (-0.6%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T19:38:43Z): peak 5,552 MB vs 373 MB (+5,179 MB), Power Query 5,223 MB vs 190 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 162 MB. The refresh may use the SKU maximum minus this: 25,438 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,904 MB: OVER (191%); F16 4,958 MB: OVER (112%); F32 10,078 MB: fits (55%); F64 25,438 MB: fits (22%); PPU 102,238 MB: fits (5%); F2-csv 2,904 MB: OVER (191%); F2-sql 2,904 MB: OVER (191%); F64-NE 25,438 MB: fits (22%); F64-NE-csv 25,438 MB: fits (22%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        232.0     0.2       0
                         Customer Stats.Customer Stats       TabularRefresh        227.7     2.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        158.8    22.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        156.8    22.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        156.4    22.5 2349091
                         Customer Stats.Customer Stats           ExecuteSql        127.7     0.0       0
                         Customer Stats.Customer Stats              Process         99.9     2.6       0
                         Customer Stats.Customer Stats             ReadData         99.3     2.1  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.2    10.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.9     7.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.1     1.8       0
                                Sales.Sales Line Label       TabularRefresh          6.5     6.3       0
```

## Log

```
2026-11-20T19:48:00Z run 20261120T194546Z-v99q-5a05: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T19:48:08Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T19:48:09Z F64-NE-csv: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T19:48:11Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T19:48:38Z F64-NE-csv: model size in memory before the refresh: 162.1 MB
2026-11-20T19:48:38Z F64-NE-csv: refresh started, request 33a94783-feb0-46a9-a95d-f225d563eff3
2026-11-20T19:52:49Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T19:52:49Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T19:53:38Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T19:53:56Z F64-NE-csv: model size in memory right after the refresh: 162.1 MB
```
