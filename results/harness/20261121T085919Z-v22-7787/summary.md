# Harness run 20261121T085919Z-v22-7787

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 81d81e83-025d-4a99-ad7b-b404c1ba8173
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 613 MB, Power Query 374 MB, duration 1 min, CPU 124 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request 56be6caa-2639-4865-83f1-f822e2d38ab7, 2026-11-21T09:00:08.34 to 2026-11-21T09:01:27.783, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-csv data-1m-v1: refreshed, peak 777 MB (2026-11-21T08:06:50Z).
  - Peak change: -164 MB (-21.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T08:14:45Z): peak 613 MB vs 997 MB (-384 MB), Power Query 374 MB vs 920 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 133 MB. The refresh may use the SKU maximum minus this: 25,467 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,933 MB: fits (21%); F16 4,987 MB: fits (12%); F32 10,107 MB: fits (6%); F64 25,467 MB: fits (2%); PPU 102,267 MB: fits (1%); F2-csv 2,933 MB: fits (21%); F2-sql 2,933 MB: fits (21%); F64-NE 25,467 MB: fits (2%); F64-NE-csv 25,467 MB: fits (2%); F64-NE-api 25,467 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         70.6     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         62.6    23.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         59.8    23.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         59.4    23.1 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.3    10.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          8.0     7.9       0
                                Sales.Sales Line Label       TabularRefresh          5.4     5.2       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.9     2.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.9     2.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.8     2.0  104990
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          2.7     0.0       0
                                   Sales.Customer Name       TabularRefresh          2.0     1.7       0
```

## Log

```
2026-11-21T08:59:43Z run 20261121T085919Z-v22-7787: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T08:59:50Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T08:59:51Z F64-NE-csv: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T08:59:51Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T09:00:08Z F64-NE-csv: model size in memory before the refresh: 132.6 MB
2026-11-21T09:00:08Z F64-NE-csv: refresh started, request 56be6caa-2639-4865-83f1-f822e2d38ab7
2026-11-21T09:01:48Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T09:01:49Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T09:03:25Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T09:03:27Z F64-NE-csv: model size in memory right after the refresh: 132.6 MB
```
