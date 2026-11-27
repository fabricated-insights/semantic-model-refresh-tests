# Harness run 20261121T082752Z-v21-7787

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: f859a03c-2afd-4e6a-977d-6f3c19afd6cd
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 3,439 MB, Power Query 3,267 MB, duration 1 min, CPU 174 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 9cf8e24a-820b-4716-8855-1362fc1b7563, 2026-11-21T08:28:42.43 to 2026-11-21T08:30:04.34, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-csv data-1m-v1: refreshed, peak 3,471 MB (2026-11-21T07:33:27Z).
  - Peak change: -32 MB (-0.9%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T08:14:45Z): peak 3,439 MB vs 997 MB (+2,442 MB), Power Query 3,267 MB vs 920 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (117%); F16 5,001 MB: fits (69%); F32 10,121 MB: fits (34%); F64 25,481 MB: fits (13%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (117%); F2-sql 2,947 MB: OVER (117%); F64-NE 25,481 MB: fits (13%); F64-NE-csv 25,481 MB: fits (13%); F64-NE-api 25,481 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint         73.4     0.1       0
                                           Customer Stats.Customer Stats       TabularRefresh         69.8     2.3       0
                                           Customer Stats.Customer Stats           ExecuteSql         60.1     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         58.0    18.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         55.6    18.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         54.4    18.1 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.3    12.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.1    11.1       0
                                           Customer Stats.Customer Stats              Process          9.6     2.3       0
                                           Customer Stats.Customer Stats             ReadData          9.1     1.9  471482
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.7     1.9       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.8     0.6       0
```

## Log

```
2026-11-21T08:28:16Z run 20261121T082752Z-v21-7787: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T08:28:23Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T08:28:25Z F64-NE-csv: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T08:28:25Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T08:28:42Z F64-NE-csv: model size in memory before the refresh: 118.6 MB
2026-11-21T08:28:42Z F64-NE-csv: refresh started, request 9cf8e24a-820b-4716-8855-1362fc1b7563
2026-11-21T08:30:22Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T08:30:23Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T08:31:11Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T08:31:45Z F64-NE-csv: model size in memory right after the refresh: 118.6 MB
```
