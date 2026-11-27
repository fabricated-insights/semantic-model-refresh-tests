# Harness run 20261121T085004Z-v99o-7787

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 798f3ca6-6913-4ee4-a6c8-bb7190527b77
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 5,206 MB, Power Query 4,915 MB, duration 4 min, CPU 298 s, rows 21,583,972, model 100 MB (Backup step in SemanticModelLogs)
- Refresh request 5fede1d0-298f-4d38-920c-9e6d52908317, 2026-11-21T08:52:55.533 to 2026-11-21T08:57:05.603, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99o-sorts on F64-NE-csv data-1m-v1: refreshed, peak 5,226 MB (2026-11-21T08:00:55Z).
  - Peak change: -20 MB (-0.4%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T08:14:45Z): peak 5,206 MB vs 997 MB (+4,209 MB), Power Query 4,915 MB vs 920 MB, model 100 MB vs 73 MB.
- Model size in memory when the full refresh started: 134 MB. The refresh may use the SKU maximum minus this: 25,466 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,932 MB: OVER (178%); F16 4,986 MB: OVER (104%); F32 10,106 MB: fits (52%); F64 25,466 MB: fits (20%); PPU 102,266 MB: fits (5%); F2-csv 2,932 MB: OVER (178%); F2-sql 2,932 MB: OVER (178%); F64-NE 25,466 MB: fits (20%); F64-NE-csv 25,466 MB: fits (20%); F64-NE-api 25,466 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        240.6     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        230.0    21.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        130.4    21.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        130.1    21.2 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         99.5     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.7     7.3       0
                                Sales.Sales Line Label       TabularRefresh          5.7     5.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.4     5.3       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.1     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.9     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.7     1.6  104990
  Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          2.4     0.1       0
```

## Log

```
2026-11-21T08:52:19Z run 20261121T085004Z-v99o-7787: variant=v99o-sorts data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T08:52:29Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T08:52:31Z F64-NE-csv: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T08:52:31Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T08:52:55Z F64-NE-csv: model size in memory before the refresh: 133.8 MB
2026-11-21T08:52:55Z F64-NE-csv: refresh started, request 5fede1d0-298f-4d38-920c-9e6d52908317
2026-11-21T08:57:06Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T08:57:06Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T08:58:42Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T08:58:44Z F64-NE-csv: model size in memory right after the refresh: 133.8 MB
```
