# Harness run 20261121T075240Z-v99o-7787

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: b26ab262-45e2-4fca-b90e-7b17b47ece0e
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 5,226 MB, Power Query 4,937 MB, duration 5 min, CPU 409 s, rows 21,583,972, model 100 MB (Backup step in SemanticModelLogs)
- Refresh request 7b19206c-4d57-483d-a785-ca3d4036487c, 2026-11-21T07:53:37.08 to 2026-11-21T07:59:02.487, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99o-sorts on F64-NE-csv data-1m-v1: refreshed, peak 7,344 MB (2026-11-20T21:40:29Z).
  - Peak change: -2,118 MB (-28.8%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T07:12:54Z): peak 5,226 MB vs 757 MB (+4,469 MB), Power Query 4,937 MB vs 720 MB, model 100 MB vs 73 MB.
- Model size in memory when the full refresh started: 99 MB. The refresh may use the SKU maximum minus this: 25,501 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,967 MB: OVER (176%); F16 5,021 MB: OVER (104%); F32 10,141 MB: fits (52%); F64 25,501 MB: fits (20%); PPU 102,301 MB: fits (5%); F2-csv 2,967 MB: OVER (176%); F2-sql 2,967 MB: OVER (176%); F64-NE 25,501 MB: fits (20%); F64-NE-csv 25,501 MB: fits (20%); F64-NE-api 25,501 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        316.8     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        302.5    20.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        205.5    20.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        205.2    20.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         96.9     0.0       0
                                                  Sales.Sales Line Label       TabularRefresh          5.4     5.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.9     7.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.6     4.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.4     1.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.4     1.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.3     1.5  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.2     0.7       0
```

## Log

```
2026-11-21T07:53:06Z run 20261121T075240Z-v99o-7787: variant=v99o-sorts data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T07:53:18Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T07:53:20Z F64-NE-csv: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T07:53:20Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T07:53:36Z F64-NE-csv: model size in memory before the refresh: 99.0 MB
2026-11-21T07:53:37Z F64-NE-csv: refresh started, request 7b19206c-4d57-483d-a785-ca3d4036487c
2026-11-21T07:59:18Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T07:59:18Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T08:00:53Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T08:00:56Z F64-NE-csv: model size in memory right after the refresh: 133.8 MB
```
