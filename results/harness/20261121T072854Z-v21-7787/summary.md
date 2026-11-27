# Harness run 20261121T072854Z-v21-7787

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: daa6a083-018b-4e96-b1ff-b1b6e272f6da
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 3,471 MB, Power Query 3,277 MB, duration 1 min, CPU 178 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 3a0c5c06-cc94-4914-a036-1ea13cde3580, 2026-11-21T07:30:10.477 to 2026-11-21T07:31:34.057, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-csv data-1m-v1: refreshed, peak 5,522 MB (2026-11-20T21:12:09Z).
  - Peak change: -2,051 MB (-37.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T07:12:54Z): peak 3,471 MB vs 757 MB (+2,714 MB), Power Query 3,277 MB vs 720 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (117%); F16 5,028 MB: fits (69%); F32 10,148 MB: fits (34%); F64 25,508 MB: fits (14%); PPU 102,308 MB: fits (3%); F2-csv 2,974 MB: OVER (117%); F2-sql 2,974 MB: OVER (117%); F64-NE 25,508 MB: fits (14%); F64-NE-csv 25,508 MB: fits (14%); F64-NE-api 25,508 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint         74.7     0.1       0
                                           Customer Stats.Customer Stats       TabularRefresh         73.1     2.5       0
                                           Customer Stats.Customer Stats           ExecuteSql         62.6     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         60.4    19.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         57.9    19.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         56.4    19.0 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.9    13.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.7    11.7       0
                                           Customer Stats.Customer Stats              Process         10.5     2.4       0
                                           Customer Stats.Customer Stats             ReadData          9.9     2.0  471482
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.3     1.8       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.4     0.8       0
```

## Log

```
2026-11-21T07:29:41Z run 20261121T072854Z-v21-7787: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T07:29:50Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T07:29:51Z F64-NE-csv: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T07:29:51Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T07:30:10Z F64-NE-csv: model size in memory before the refresh: 92.1 MB
2026-11-21T07:30:10Z F64-NE-csv: refresh started, request 3a0c5c06-cc94-4914-a036-1ea13cde3580
2026-11-21T07:31:51Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T07:31:51Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T07:33:26Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T07:33:28Z F64-NE-csv: model size in memory right after the refresh: 118.6 MB
```
