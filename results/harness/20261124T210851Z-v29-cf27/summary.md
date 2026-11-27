# Harness run 20261124T210851Z-v29-cf27

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: bcde356d-f19e-42b8-8c16-b1bdae868474
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 768 MB, Power Query 447 MB, duration 1 min, CPU 54 s, rows 2,561,140, model 69 MB (Backup step in SemanticModelLogs)
- Refresh request 90f9b4be-33e1-45b0-b1ab-e0a346d9daea, 2026-11-24T21:09:58.667 to 2026-11-24T21:10:37.667, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v29-keys-as-text on F64 data-1m-v1: refreshed, peak 747 MB (2026-11-24T20:43:27Z).
  - Peak change: +21 MB (+2.8%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 142 MB. The refresh may use the SKU maximum minus this: 25,458 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,924 MB: fits (26%); F16 4,978 MB: fits (15%); F32 10,098 MB: fits (8%); F64 25,458 MB: fits (3%); PPU 102,258 MB: fits (1%); F2-csv 2,924 MB: fits (26%); F2-sql 2,924 MB: fits (26%); F64-NE 25,458 MB: fits (3%); F64-NE-csv 25,458 MB: fits (3%); F64-NE-api 25,458 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8a2beb05-98b9-4e44-92de-799777abce23 TabularSequencePoint         34.6     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         28.6    13.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         28.1    13.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         27.6    13.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.5     5.5       0
                                                                                       Commit          2.3     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.8     0.8       0
                                                      Sales.Order Number       TabularRefresh          1.6     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     0.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.2     0.8  104990
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          0.6     1.5       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          0.6     0.2       0
```

## Log

```
2026-11-24T21:09:25Z run 20261124T210851Z-v29-cf27: variant=v29-keys-as-text data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T21:09:33Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T21:09:35Z F64: v29-keys-as-text is 8a2beb05-98b9-4e44-92de-799777abce23, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T21:09:58Z F64: model size in memory before the refresh: 141.9 MB
2026-11-24T21:09:58Z F64: refresh started, request 90f9b4be-33e1-45b0-b1ab-e0a346d9daea
2026-11-24T21:10:44Z F64: refresh refreshed (Completed) 
2026-11-24T21:10:44Z F64: monitoring database Monitoring KQL database
2026-11-24T21:12:20Z F64: ExecutionMetrics event found
2026-11-24T21:12:22Z F64: model size in memory right after the refresh: 141.9 MB
```
