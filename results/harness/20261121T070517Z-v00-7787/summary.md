# Harness run 20261121T070517Z-v00-7787

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 1f2a062a-27c4-4f80-8b8b-7d4df5cf1366
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 757 MB, Power Query 720 MB, duration 1 min, CPU 120 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request f95ae342-917e-463a-b3d5-b61ddf07d3ae, 2026-11-21T07:08:35.05 to 2026-11-21T07:09:58.643, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-csv data-1m-v1: refreshed, peak 376 MB (2026-11-20T20:45:40Z).
  - Peak change: +381 MB (+101.3%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (25%); F16 5,054 MB: fits (15%); F32 10,174 MB: fits (7%); F64 25,534 MB: fits (3%); PPU 102,334 MB: fits (1%); F2-csv 3,000 MB: fits (25%); F2-sql 3,000 MB: fits (25%); F64-NE 25,534 MB: fits (3%); F64-NE-csv 25,534 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint         75.6     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         74.8    21.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         68.9    21.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         68.4    21.6 2349091
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         11.9     2.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.1    12.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.9    10.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          7.8     2.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          7.7     2.2  104990
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          5.8     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          5.2     0.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql          4.0     0.0       0
```

## Log

```
2026-11-21T07:06:22Z run 20261121T070517Z-v00-7787: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T07:06:31Z F64-NE-csv: update from Git 60121ef8ce044100413e9d5e6e09c655b7a4c229 -> a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T07:08:17Z F64-NE-csv: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T07:08:17Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T07:08:34Z F64-NE-csv: model size in memory before the refresh: 66.2 MB
2026-11-21T07:08:35Z F64-NE-csv: refresh started, request f95ae342-917e-463a-b3d5-b61ddf07d3ae
2026-11-21T07:10:15Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T07:10:15Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T07:12:52Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T07:12:55Z F64-NE-csv: model size in memory right after the refresh: 92.7 MB
```
