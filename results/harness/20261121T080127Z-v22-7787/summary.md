# Harness run 20261121T080127Z-v22-7787

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: cbd7aa6e-2274-4011-913b-d18d7d3a20c9
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 777 MB, Power Query 663 MB, duration 1 min, CPU 137 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request e266bc74-2878-49b6-80c2-0617db946f36, 2026-11-21T08:02:31.413 to 2026-11-21T08:04:00.12, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-csv data-1m-v1: refreshed, peak 775 MB (2026-11-20T21:48:54Z).
  - Peak change: +2 MB (+0.3%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T07:12:54Z): peak 777 MB vs 757 MB (+20 MB), Power Query 663 MB vs 720 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 98 MB. The refresh may use the SKU maximum minus this: 25,502 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,968 MB: fits (26%); F16 5,022 MB: fits (15%); F32 10,142 MB: fits (8%); F64 25,502 MB: fits (3%); PPU 102,302 MB: fits (1%); F2-csv 2,968 MB: fits (26%); F2-sql 2,968 MB: fits (26%); F64-NE 25,502 MB: fits (3%); F64-NE-csv 25,502 MB: fits (3%); F64-NE-api 25,502 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         79.5     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         71.4    24.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         69.6    24.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         69.2    24.7 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.8     9.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.5     7.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.1     2.7       0
                                                  Sales.Sales Line Label       TabularRefresh          5.8     5.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.3     2.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          4.1     2.5  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.2     1.1       0
                                                     Sales.Customer Name       TabularRefresh          2.4     2.1       0
```

## Log

```
2026-11-21T08:02:03Z run 20261121T080127Z-v22-7787: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T08:02:11Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T08:02:14Z F64-NE-csv: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T08:02:14Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T08:02:31Z F64-NE-csv: model size in memory before the refresh: 97.8 MB
2026-11-21T08:02:31Z F64-NE-csv: refresh started, request e266bc74-2878-49b6-80c2-0617db946f36
2026-11-21T08:04:12Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T08:04:12Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T08:06:49Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T08:06:51Z F64-NE-csv: model size in memory right after the refresh: 132.6 MB
```
