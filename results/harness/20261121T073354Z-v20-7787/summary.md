# Harness run 20261121T073354Z-v20-7787

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 7668ef42-02e4-4d40-b91a-f932ec0aeee8
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 4,610 MB, Power Query 4,559 MB, duration 13 min, CPU 1,113 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 0ffa9084-d2b5-428f-8a8c-a7447cdaaa9f, 2026-11-21T07:37:15.803 to 2026-11-21T07:50:28.153, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64-NE-csv data-1m-v1: refreshed, peak 7,205 MB (2026-11-20T21:26:01Z).
  - Peak change: -2,595 MB (-36.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T07:12:54Z): peak 4,610 MB vs 757 MB (+3,853 MB), Power Query 4,559 MB vs 720 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (154%); F16 5,055 MB: fits (91%); F32 10,175 MB: fits (45%); F64 25,535 MB: fits (18%); PPU 102,335 MB: fits (5%); F2-csv 3,001 MB: OVER (154%); F2-sql 3,001 MB: OVER (154%); F64-NE 25,535 MB: fits (18%); F64-NE-csv 25,535 MB: fits (18%); F64-NE-api 25,535 MB: fits (18%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        783.9     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        781.3    22.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        580.6    21.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        580.2    21.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        200.6     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.0     9.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.8     7.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.1     1.8       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.0     0.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.7     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.6     1.7  104990
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql          2.3     0.0       0
```

## Log

```
2026-11-21T07:36:37Z run 20261121T073354Z-v20-7787: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T07:36:46Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T07:36:48Z F64-NE-csv: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T07:36:48Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T07:37:15Z F64-NE-csv: model size in memory before the refresh: 65.3 MB
2026-11-21T07:37:15Z F64-NE-csv: refresh started, request 0ffa9084-d2b5-428f-8a8c-a7447cdaaa9f
2026-11-21T07:50:58Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T07:50:58Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T07:51:47Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T07:51:50Z F64-NE-csv: model size in memory right after the refresh: 91.9 MB
```
