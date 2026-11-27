# Harness run 20261121T090401Z-v00-7787

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: e1744181-adcf-498e-9cfe-e578f3449c18
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 1,025 MB, Power Query 1,011 MB, duration 2 min, CPU 156 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 8d7f9220-1e01-4b3d-9bb7-96402419c9a0, 2026-11-21T09:06:28.457 to 2026-11-21T09:08:56.273, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-csv data-1m-v1: refreshed, peak 997 MB (2026-11-21T08:14:45Z).
  - Peak change: +28 MB (+2.8%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 93 MB. The refresh may use the SKU maximum minus this: 25,507 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,973 MB: fits (34%); F16 5,027 MB: fits (20%); F32 10,147 MB: fits (10%); F64 25,507 MB: fits (4%); PPU 102,307 MB: fits (1%); F2-csv 2,973 MB: fits (34%); F2-sql 2,973 MB: fits (34%); F64-NE 25,507 MB: fits (4%); F64-NE-csv 25,507 MB: fits (4%); F64-NE-api 25,507 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        138.1     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        136.9    24.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        126.1    24.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        125.6    24.3 2349091
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         21.8     2.2       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh         12.9     0.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         12.1    13.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.9    11.8       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh         11.7     0.2       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh         11.3     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc           ExecuteSql         11.2     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql         11.2     0.0       0
```

## Log

```
2026-11-21T09:05:56Z run 20261121T090401Z-v00-7787: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T09:06:02Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T09:06:04Z F64-NE-csv: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T09:06:04Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T09:06:28Z F64-NE-csv: model size in memory before the refresh: 92.7 MB
2026-11-21T09:06:28Z F64-NE-csv: refresh started, request 8d7f9220-1e01-4b3d-9bb7-96402419c9a0
2026-11-21T09:09:09Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T09:09:09Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T09:11:46Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T09:11:48Z F64-NE-csv: model size in memory right after the refresh: 92.7 MB
```
