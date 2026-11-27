# Harness run 20261124T221638Z-v29-cf27

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 2ad6d632-736b-4068-be46-e1d9c711e9ec
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 665 MB, Power Query 398 MB, duration 1 min, CPU 59 s, rows 2,561,140, model 69 MB (Backup step in SemanticModelLogs)
- Refresh request d510e0c8-9791-46d2-b605-b6d40281844b, 2026-11-24T22:17:55.727 to 2026-11-24T22:18:30.993, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v29-keys-as-text on F64 data-1m-v1: refreshed, peak 601 MB (2026-11-24T21:50:14Z).
  - Peak change: +64 MB (+10.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 665 MB vs 667 MB (-2 MB), Power Query 398 MB vs 592 MB, model 69 MB vs 73 MB.
- Model size in memory when the full refresh started: 142 MB. The refresh may use the SKU maximum minus this: 25,458 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,924 MB: fits (23%); F16 4,978 MB: fits (13%); F32 10,098 MB: fits (7%); F64 25,458 MB: fits (3%); PPU 102,258 MB: fits (1%); F2-csv 2,924 MB: fits (23%); F2-sql 2,924 MB: fits (23%); F64-NE 25,458 MB: fits (3%); F64-NE-csv 25,458 MB: fits (3%); F64-NE-api 25,458 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  8a2beb05-98b9-4e44-92de-799777abce23 TabularSequencePoint         31.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         29.3    15.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         28.1    15.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         28.0    15.3 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.6     4.6       0
                                                                     Commit          2.8     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.5     1.1       0
                                    Sales.Order Number       TabularRefresh          1.7     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.5     1.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.4     1.0  104990
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          1.1     0.0       0
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          1.0     0.1       0
```

## Log

```
2026-11-24T22:17:22Z run 20261124T221638Z-v29-cf27: variant=v29-keys-as-text data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T22:17:30Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T22:17:32Z F64: v29-keys-as-text is 8a2beb05-98b9-4e44-92de-799777abce23, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T22:17:55Z F64: model size in memory before the refresh: 141.9 MB
2026-11-24T22:17:55Z F64: refresh started, request d510e0c8-9791-46d2-b605-b6d40281844b
2026-11-24T22:18:41Z F64: refresh refreshed (Completed) 
2026-11-24T22:18:41Z F64: monitoring database Monitoring KQL database
2026-11-24T22:20:16Z F64: ExecutionMetrics event found
2026-11-24T22:20:18Z F64: model size in memory right after the refresh: 141.9 MB
```
