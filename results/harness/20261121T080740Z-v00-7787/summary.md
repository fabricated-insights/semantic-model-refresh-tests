# Harness run 20261121T080740Z-v00-7787

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 2b7b3bdf-3ee7-4622-8b53-99ee6cf95977
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 997 MB, Power Query 920 MB, duration 2 min, CPU 167 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 2a4357ab-4fed-41a7-a436-39ff0b4293a7, 2026-11-21T08:10:27.103 to 2026-11-21T08:12:37.763, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-csv data-1m-v1: refreshed, peak 757 MB (2026-11-21T07:12:54Z).
  - Peak change: +240 MB (+31.7%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (34%); F16 5,027 MB: fits (20%); F32 10,147 MB: fits (10%); F64 25,507 MB: fits (4%); PPU 102,307 MB: fits (1%); F2-csv 2,973 MB: fits (34%); F2-sql 2,973 MB: fits (34%); F64-NE 25,507 MB: fits (4%); F64-NE-csv 25,507 MB: fits (4%); F64-NE-api 25,507 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        121.2     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        120.2    27.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        117.5    27.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        116.9    26.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.7    12.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.4    11.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          9.4     2.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          7.6     2.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          7.4     2.4  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.8     0.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          2.6     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql          1.8     0.0       0
```

## Log

```
2026-11-21T08:09:56Z run 20261121T080740Z-v00-7787: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T08:10:03Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T08:10:04Z F64-NE-csv: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T08:10:04Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T08:10:26Z F64-NE-csv: model size in memory before the refresh: 92.7 MB
2026-11-21T08:10:27Z F64-NE-csv: refresh started, request 2a4357ab-4fed-41a7-a436-39ff0b4293a7
2026-11-21T08:13:07Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T08:13:07Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T08:14:44Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T08:14:46Z F64-NE-csv: model size in memory right after the refresh: 92.7 MB
```
