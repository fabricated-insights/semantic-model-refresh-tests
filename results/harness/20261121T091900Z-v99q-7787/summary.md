# Harness run 20261121T091900Z-v99q-7787

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 4bf6a0a0-2569-4388-8b3f-5b33fcd60f77
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 3,524 MB, Power Query 3,312 MB, duration 2 min, CPU 280 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 5c7049fd-e482-4248-a77a-386f04a477d1, 2026-11-21T09:20:04.973 to 2026-11-21T09:22:09.117, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-csv data-1m-v1: refreshed, peak 3,474 MB (2026-11-21T08:27:27Z).
  - Peak change: +50 MB (+1.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T09:11:47Z): peak 3,524 MB vs 1,025 MB (+2,499 MB), Power Query 3,312 MB vs 1,011 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 162 MB. The refresh may use the SKU maximum minus this: 25,438 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,904 MB: OVER (121%); F16 4,958 MB: fits (71%); F32 10,078 MB: fits (35%); F64 25,438 MB: fits (14%); PPU 102,238 MB: fits (3%); F2-csv 2,904 MB: OVER (121%); F2-sql 2,904 MB: OVER (121%); F64-NE 25,438 MB: fits (14%); F64-NE-csv 25,438 MB: fits (14%); F64-NE-api 25,438 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        110.2     0.3       0
                         Customer Stats.Customer Stats       TabularRefresh        107.3     2.9       0
                         Customer Stats.Customer Stats           ExecuteSql         90.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         86.2    27.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         83.0    27.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         82.1    27.1 2349091
                         Customer Stats.Customer Stats              Process         17.0     2.8       0
                         Customer Stats.Customer Stats             ReadData         16.3     2.2  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.7    12.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.2    10.3       0
                                Sales.Sales Line Label       TabularRefresh          8.4     8.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.2     2.1       0
```

## Log

```
2026-11-21T09:19:38Z run 20261121T091900Z-v99q-7787: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T09:19:45Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T09:19:47Z F64-NE-csv: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T09:19:47Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T09:20:04Z F64-NE-csv: model size in memory before the refresh: 162.1 MB
2026-11-21T09:20:05Z F64-NE-csv: refresh started, request 5c7049fd-e482-4248-a77a-386f04a477d1
2026-11-21T09:22:15Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T09:22:15Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T09:24:52Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T09:24:54Z F64-NE-csv: model size in memory right after the refresh: 162.1 MB
```
