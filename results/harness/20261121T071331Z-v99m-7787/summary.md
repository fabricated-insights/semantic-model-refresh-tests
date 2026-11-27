# Harness run 20261121T071331Z-v99m-7787

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: bbb71b3d-bcc5-4675-a4f0-0ccf45450d2a
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 890 MB, Power Query 869 MB, duration 1 min, CPU 115 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request 65f52bb2-36e5-4665-99ff-0c7aa223ab4e, 2026-11-21T07:16:34.997 to 2026-11-21T07:17:53.867, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64-NE-csv data-1m-v1: refreshed, peak 452 MB (2026-11-20T20:53:30Z).
  - Peak change: +438 MB (+96.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T07:12:54Z): peak 890 MB vs 757 MB (+133 MB), Power Query 869 MB vs 720 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 101 MB. The refresh may use the SKU maximum minus this: 25,499 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,965 MB: fits (30%); F16 5,019 MB: fits (18%); F32 10,139 MB: fits (9%); F64 25,499 MB: fits (3%); PPU 102,299 MB: fits (1%); F2-csv 2,965 MB: fits (30%); F2-sql 2,965 MB: fits (30%); F64-NE 25,499 MB: fits (3%); F64-NE-csv 25,499 MB: fits (3%); F64-NE-api 25,499 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint         67.0     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         59.2    21.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         57.3    20.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         56.9    20.8 2349091
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         10.1     1.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql          7.5     0.0       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          7.4     0.0       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc           ExecuteSql          7.3     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.3     9.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.0     7.0       0
                                Sales.Sales Line Label       TabularRefresh          5.5     5.3       0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          2.7     0.1       0
```

## Log

```
2026-11-21T07:15:59Z run 20261121T071331Z-v99m-7787: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T07:16:08Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T07:16:09Z F64-NE-csv: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T07:16:09Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T07:16:34Z F64-NE-csv: model size in memory before the refresh: 101.3 MB
2026-11-21T07:16:35Z F64-NE-csv: refresh started, request 65f52bb2-36e5-4665-99ff-0c7aa223ab4e
2026-11-21T07:18:15Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T07:18:15Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T07:20:52Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T07:20:54Z F64-NE-csv: model size in memory right after the refresh: 136.1 MB
```
