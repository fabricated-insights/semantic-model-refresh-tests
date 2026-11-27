# Harness run 20261124T221225Z-v29-cf27

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: df6a9293-7602-48bb-8c53-d9ec6be79842
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 661 MB, Power Query 351 MB, duration 1 min, CPU 57 s, rows 2,561,140, model 69 MB (Backup step in SemanticModelLogs)
- Refresh request 1cfdfbc8-683c-46cf-81cc-151238ec5f7c, 2026-11-24T22:13:31.55 to 2026-11-24T22:14:12.107, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v29-keys-as-text on F64 data-1m-v1: refreshed, peak 725 MB (2026-11-24T21:45:07Z).
  - Peak change: -64 MB (-8.8%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 142 MB. The refresh may use the SKU maximum minus this: 25,458 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,924 MB: fits (23%); F16 4,978 MB: fits (13%); F32 10,098 MB: fits (7%); F64 25,458 MB: fits (3%); PPU 102,258 MB: fits (1%); F2-csv 2,924 MB: fits (23%); F2-sql 2,924 MB: fits (23%); F64-NE 25,458 MB: fits (3%); F64-NE-csv 25,458 MB: fits (3%); F64-NE-api 25,458 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8a2beb05-98b9-4e44-92de-799777abce23 TabularSequencePoint         35.5     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         29.3    15.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         28.8    15.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         28.6    15.0 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.7     4.7       0
                                                                                       Commit          2.2     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.9     1.0       0
                                                      Sales.Order Number       TabularRefresh          1.7     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.4     0.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.3     0.9  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          0.6     0.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          0.5     0.0       0
```

## Log

```
2026-11-24T22:13:01Z run 20261124T221225Z-v29-cf27: variant=v29-keys-as-text data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T22:13:09Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T22:13:11Z F64: v29-keys-as-text is 8a2beb05-98b9-4e44-92de-799777abce23, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T22:13:31Z F64: model size in memory before the refresh: 141.9 MB
2026-11-24T22:13:31Z F64: refresh started, request 1cfdfbc8-683c-46cf-81cc-151238ec5f7c
2026-11-24T22:14:17Z F64: refresh refreshed (Completed) 
2026-11-24T22:14:17Z F64: monitoring database Monitoring KQL database
2026-11-24T22:15:52Z F64: ExecutionMetrics event found
2026-11-24T22:16:10Z F64: model size in memory right after the refresh: 141.9 MB
```
