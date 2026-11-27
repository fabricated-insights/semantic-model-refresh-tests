# Harness run 20261121T092542Z-v21-7787

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"}
- Notebook run: 577b7d01-58dd-466e-860f-a43d8d7c9482
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 3,805 MB, Power Query 3,525 MB, duration 1 min, CPU 172 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 371ce747-9438-48db-9b46-79d615135eed, 2026-11-21T09:28:49.927 to 2026-11-21T09:30:08.667, workspace at a05b944, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64-NE-csv data-1m-v1: refreshed, peak 3,439 MB (2026-11-21T08:31:44Z).
  - Peak change: +366 MB (+10.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-21T09:11:47Z): peak 3,805 MB vs 1,025 MB (+2,780 MB), Power Query 3,525 MB vs 1,011 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (129%); F16 5,001 MB: fits (76%); F32 10,121 MB: fits (38%); F64 25,481 MB: fits (15%); PPU 102,281 MB: fits (4%); F2-csv 2,947 MB: OVER (129%); F2-sql 2,947 MB: OVER (129%); F64-NE 25,481 MB: fits (15%); F64-NE-csv 25,481 MB: fits (15%); F64-NE-api 25,481 MB: fits (15%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint         70.1     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh         68.5     2.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         58.9    20.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.4    20.0       0
                         Customer Stats.Customer Stats           ExecuteSql         56.0     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         55.0    19.8 2349091
                         Customer Stats.Customer Stats              Process         12.5     2.2       0
                         Customer Stats.Customer Stats             ReadData         11.9     1.8  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.8    13.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.7    11.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.3     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.5     1.6       0
```

## Log

```
2026-11-21T09:28:16Z run 20261121T092542Z-v21-7787: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-csv'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "csv-switch": "a05b9442ef5ba99e78027690c12cce74b9c285bc"} pipeline_run=778782aa-2304-4966-9c52-fd239654e060
2026-11-21T09:28:24Z F64-NE-csv: workspace already at a05b9442ef5ba99e78027690c12cce74b9c285bc
2026-11-21T09:28:26Z F64-NE-csv: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T09:28:26Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-21T09:28:49Z F64-NE-csv: model size in memory before the refresh: 118.6 MB
2026-11-21T09:28:50Z F64-NE-csv: refresh started, request 371ce747-9438-48db-9b46-79d615135eed
2026-11-21T09:30:30Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-21T09:30:30Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-21T09:32:05Z F64-NE-csv: ExecutionMetrics event found
2026-11-21T09:32:07Z F64-NE-csv: model size in memory right after the refresh: 118.6 MB
```
