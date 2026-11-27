# Harness run 20261121T072136Z-v99q-7787

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 604110fb-fad9-4106-826b-5106cb91b1a9
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 3,479 MB, Power Query 3,256 MB, duration 2 min, CPU 286 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 1ced258f-6048-4a59-b29f-6d04cb272818, 2026-11-21T07:24:24.797 to 2026-11-21T07:26:37, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-csv data-1m-v1: refreshed, peak 5,564 MB (2026-11-20T21:02:00Z).
  - Peak change: -2,085 MB (-37.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T07:12:54Z): peak 3,479 MB vs 757 MB (+2,722 MB), Power Query 3,256 MB vs 720 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 127 MB. The refresh may use the SKU maximum minus this: 25,473 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,939 MB: OVER (118%); F16 4,993 MB: fits (70%); F32 10,113 MB: fits (34%); F64 25,473 MB: fits (14%); PPU 102,273 MB: fits (3%); F2-csv 2,939 MB: OVER (118%); F2-sql 2,939 MB: OVER (118%); F64-NE 25,473 MB: fits (14%); F64-NE-csv 25,473 MB: fits (14%); F64-NE-api 25,473 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        119.8     0.3       0
                         Customer Stats.Customer Stats       TabularRefresh        115.1     2.6       0
                         Customer Stats.Customer Stats           ExecuteSql         97.6     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         83.0    25.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         79.0    25.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         78.3    25.6 2349091
                         Customer Stats.Customer Stats              Process         17.3     2.5       0
                         Customer Stats.Customer Stats             ReadData         16.6     2.1  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         10.3    12.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.0    10.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          8.4     2.4       0
                                Sales.Sales Line Label       TabularRefresh          7.3     7.0       0
```

## Log

```
2026-11-21T07:23:49Z run 20261121T072136Z-v99q-7787: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T07:23:57Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T07:23:59Z F64-NE-csv: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T07:23:59Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T07:24:24Z F64-NE-csv: model size in memory before the refresh: 127.3 MB
2026-11-21T07:24:24Z F64-NE-csv: refresh started, request 1ced258f-6048-4a59-b29f-6d04cb272818
2026-11-21T07:27:05Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T07:27:05Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T07:27:54Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T07:28:28Z F64-NE-csv: model size in memory right after the refresh: 162.1 MB
```
