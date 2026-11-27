# Harness run 20261124T204404Z-v29-cf27

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 2985aea0-d3c2-4625-b8a4-0054387d2bb3
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 666 MB, Power Query 400 MB, duration 1 min, CPU 56 s, rows 2,561,140, model 69 MB (Backup step in SemanticModelLogs)
- Refresh request 73737554-777b-4a52-b654-4f245dca99c8, 2026-11-24T20:45:11.42 to 2026-11-24T20:45:46.713, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v29-keys-as-text on F64 data-1m-v1: refreshed, peak 666 MB (2026-11-24T20:12:12Z).
  - Peak change: +0 MB (+0.0%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 666 MB vs 667 MB (-1 MB), Power Query 400 MB vs 592 MB, model 69 MB vs 73 MB.
- Model size in memory when the full refresh started: 142 MB. The refresh may use the SKU maximum minus this: 25,458 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,924 MB: fits (23%); F16 4,978 MB: fits (13%); F32 10,098 MB: fits (7%); F64 25,458 MB: fits (3%); PPU 102,258 MB: fits (1%); F2-csv 2,924 MB: fits (23%); F2-sql 2,924 MB: fits (23%); F64-NE 25,458 MB: fits (3%); F64-NE-csv 25,458 MB: fits (3%); F64-NE-api 25,458 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  8a2beb05-98b9-4e44-92de-799777abce23 TabularSequencePoint         30.5     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         28.6    13.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         27.5    13.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         27.3    13.8 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.8     4.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.3     1.0       0
                                                                     Commit          2.2     0.0       0
                                    Sales.Order Number       TabularRefresh          1.6     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.4     1.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.3     0.9  104990
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          1.0     0.0       0
  Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          0.9     0.0       0
```

## Log

```
2026-11-24T20:44:41Z run 20261124T204404Z-v29-cf27: variant=v29-keys-as-text data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T20:44:50Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T20:44:51Z F64: v29-keys-as-text is 8a2beb05-98b9-4e44-92de-799777abce23, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T20:45:11Z F64: model size in memory before the refresh: 141.9 MB
2026-11-24T20:45:11Z F64: refresh started, request 73737554-777b-4a52-b654-4f245dca99c8
2026-11-24T20:45:56Z F64: refresh refreshed (Completed) 
2026-11-24T20:45:57Z F64: monitoring database Monitoring KQL database
2026-11-24T20:47:32Z F64: ExecutionMetrics event found
2026-11-24T20:47:34Z F64: model size in memory right after the refresh: 141.9 MB
```
