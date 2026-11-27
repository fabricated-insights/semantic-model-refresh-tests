# Harness run 20261121T081526Z-v99m-7787

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 04bb8474-af9f-44e4-b63e-190671446987
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 835 MB, Power Query 815 MB, duration 1 min, CPU 122 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request 44a63723-6dd6-4180-9667-0146d590094d, 2026-11-21T08:18:33.4 to 2026-11-21T08:19:52.13, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64-NE-csv data-1m-v1: refreshed, peak 890 MB (2026-11-21T07:20:53Z).
  - Peak change: -55 MB (-6.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T08:14:45Z): peak 835 MB vs 997 MB (-162 MB), Power Query 815 MB vs 920 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 136 MB. The refresh may use the SKU maximum minus this: 25,464 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,930 MB: fits (28%); F16 4,984 MB: fits (17%); F32 10,104 MB: fits (8%); F64 25,464 MB: fits (3%); PPU 102,264 MB: fits (1%); F2-csv 2,930 MB: fits (28%); F2-sql 2,930 MB: fits (28%); F64-NE 25,464 MB: fits (3%); F64-NE-csv 25,464 MB: fits (3%); F64-NE-api 25,464 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint         69.0     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         60.6    23.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         59.0    22.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         58.6    22.7 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.4     9.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.2     7.2       0
                                                  Sales.Sales Line Label       TabularRefresh          6.1     5.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.1     2.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.0     1.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.9     1.9  104990
                                                     Sales.Customer Name       TabularRefresh          2.4     2.1       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.8     0.9       0
```

## Log

```
2026-11-21T08:17:59Z run 20261121T081526Z-v99m-7787: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T08:18:05Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T08:18:06Z F64-NE-csv: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T08:18:06Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T08:18:33Z F64-NE-csv: model size in memory before the refresh: 136.1 MB
2026-11-21T08:18:33Z F64-NE-csv: refresh started, request 44a63723-6dd6-4180-9667-0146d590094d
2026-11-21T08:20:13Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T08:20:14Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T08:21:49Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T08:21:51Z F64-NE-csv: model size in memory right after the refresh: 136.1 MB
```
