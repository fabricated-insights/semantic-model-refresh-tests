# Harness run 20261121T083218Z-v20-7787

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 89e4ad5a-4225-425d-8f5a-302050799201
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 5,185 MB, Power Query 4,918 MB, duration 14 min, CPU 1,343 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 532605bc-7f49-4920-8154-7823ad1cc4a6, 2026-11-21T08:33:17.813 to 2026-11-21T08:47:27.07, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64-NE-csv data-1m-v1: refreshed, peak 4,610 MB (2026-11-21T07:51:48Z).
  - Peak change: +575 MB (+12.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T08:14:45Z): peak 5,185 MB vs 997 MB (+4,188 MB), Power Query 4,918 MB vs 920 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (174%); F16 5,028 MB: OVER (103%); F32 10,148 MB: fits (51%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (174%); F2-sql 2,974 MB: OVER (174%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        841.2     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        836.9    20.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        630.1    20.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        629.7    20.0 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        206.7     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.7     9.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.6     7.6       0
                                                                                       Commit          4.9     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.8     1.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.7     1.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.6     1.8  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.5     0.6       0
```

## Log

```
2026-11-21T08:32:52Z run 20261121T083218Z-v20-7787: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T08:32:58Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T08:33:00Z F64-NE-csv: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T08:33:00Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T08:33:17Z F64-NE-csv: model size in memory before the refresh: 91.9 MB
2026-11-21T08:33:17Z F64-NE-csv: refresh started, request 532605bc-7f49-4920-8154-7823ad1cc4a6
2026-11-21T08:47:30Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T08:47:30Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T08:49:06Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T08:49:09Z F64-NE-csv: model size in memory right after the refresh: 91.9 MB
```
