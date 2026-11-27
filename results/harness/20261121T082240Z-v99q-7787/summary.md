# Harness run 20261121T082240Z-v99q-7787

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 2158bd7e-4e5f-453c-9443-e8d28aff0134
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 3,474 MB, Power Query 3,240 MB, duration 2 min, CPU 232 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 459539e3-a90f-49d7-a17f-ea6beb1e240e, 2026-11-21T08:23:39.967 to 2026-11-21T08:25:27.803, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-csv data-1m-v1: refreshed, peak 3,479 MB (2026-11-21T07:28:27Z).
  - Peak change: -5 MB (-0.1%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T08:14:45Z): peak 3,474 MB vs 997 MB (+2,477 MB), Power Query 3,240 MB vs 920 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 162 MB. The refresh may use the SKU maximum minus this: 25,438 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,904 MB: OVER (120%); F16 4,958 MB: fits (70%); F32 10,078 MB: fits (34%); F64 25,438 MB: fits (14%); PPU 102,238 MB: fits (3%); F2-csv 2,904 MB: OVER (120%); F2-sql 2,904 MB: OVER (120%); F64-NE 25,438 MB: fits (14%); F64-NE-csv 25,438 MB: fits (14%); F64-NE-api 25,438 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint         94.9     0.2       0
                         Customer Stats.Customer Stats       TabularRefresh         93.0     2.6       0
                         Customer Stats.Customer Stats           ExecuteSql         81.5     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         67.8    24.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         64.5    24.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         64.1    24.3 2349091
                         Customer Stats.Customer Stats              Process         11.5     2.5       0
                         Customer Stats.Customer Stats             ReadData         10.8     2.0  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.9    10.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.7     7.7       0
                                Sales.Sales Line Label       TabularRefresh          6.4     6.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.0     2.4       0
```

## Log

```
2026-11-21T08:23:13Z run 20261121T082240Z-v99q-7787: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T08:23:21Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T08:23:22Z F64-NE-csv: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T08:23:22Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T08:23:39Z F64-NE-csv: model size in memory before the refresh: 162.1 MB
2026-11-21T08:23:40Z F64-NE-csv: refresh started, request 459539e3-a90f-49d7-a17f-ea6beb1e240e
2026-11-21T08:25:50Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T08:25:50Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T08:27:25Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T08:27:27Z F64-NE-csv: model size in memory right after the refresh: 162.1 MB
```
