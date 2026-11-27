# Harness run 20261120T205404Z-v99q-5a05

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 78d611f2-7792-45fd-9df4-af8d50f2360c
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 5,564 MB, Power Query 5,230 MB, duration 4 min, CPU 495 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request f304866b-f8aa-42ee-af16-3f03ceda1015, 2026-11-20T20:56:43.233 to 2026-11-20T21:00:45.42, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-csv data-1m-v1: refreshed, peak 5,552 MB (2026-11-20T19:53:55Z).
  - Peak change: +12 MB (+0.2%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T20:45:40Z): peak 5,564 MB vs 376 MB (+5,188 MB), Power Query 5,230 MB vs 193 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 162 MB. The refresh may use the SKU maximum minus this: 25,438 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,904 MB: OVER (192%); F16 4,958 MB: OVER (112%); F32 10,078 MB: fits (55%); F64 25,438 MB: fits (22%); PPU 102,238 MB: fits (5%); F2-csv 2,904 MB: OVER (192%); F2-sql 2,904 MB: OVER (192%); F64-NE 25,438 MB: fits (22%); F64-NE-csv 25,438 MB: fits (22%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        232.3     0.2       0
                         Customer Stats.Customer Stats       TabularRefresh        228.7     2.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        170.1    23.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        167.6    23.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        167.1    23.2 2349091
                         Customer Stats.Customer Stats           ExecuteSql        139.2     0.0       0
                         Customer Stats.Customer Stats              Process         89.4     2.7       0
                         Customer Stats.Customer Stats             ReadData         88.8     2.3  471482
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          9.1     2.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.9    10.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.7     7.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          6.6     2.2       0
```

## Log

```
2026-11-20T20:56:09Z run 20261120T205404Z-v99q-5a05: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T20:56:17Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T20:56:18Z F64-NE-csv: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T20:56:18Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T20:56:43Z F64-NE-csv: model size in memory before the refresh: 162.1 MB
2026-11-20T20:56:43Z F64-NE-csv: refresh started, request f304866b-f8aa-42ee-af16-3f03ceda1015
2026-11-20T21:00:54Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T21:00:54Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T21:01:43Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T21:02:01Z F64-NE-csv: model size in memory right after the refresh: 162.1 MB
```
