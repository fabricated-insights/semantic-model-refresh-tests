# Harness run 20261124T200244Z-v29-cf27

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 0ea3a7bc-a725-412b-bad0-fcc3a95fe2f3
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 776 MB, Power Query 462 MB, duration 1 min, CPU 55 s, rows 2,561,140, model 69 MB (Backup step in SemanticModelLogs)
- Refresh request 7b2f3327-4eff-479e-9774-62ec1d64524f, 2026-11-24T20:05:40.493 to 2026-11-24T20:06:21.007, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v29-keys-as-text on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 878 MB. The refresh may use the SKU maximum minus this: 24,722 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,188 MB: fits (35%); F16 4,242 MB: fits (18%); F32 9,362 MB: fits (8%); F64 24,722 MB: fits (3%); PPU 101,522 MB: fits (1%); F2-csv 2,188 MB: fits (35%); F2-sql 2,188 MB: fits (35%); F64-NE 24,722 MB: fits (3%); F64-NE-csv 24,722 MB: fits (3%); F64-NE-api 24,722 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8a2beb05-98b9-4e44-92de-799777abce23 TabularSequencePoint         35.2     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         28.6    14.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         28.1    14.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         27.9    14.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.3     5.3       0
                                                                                       Commit          2.6     0.0       0
                                                      Sales.Order Number       TabularRefresh          1.7     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.6     1.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     1.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.2     0.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.2     1.0  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be           ExecuteSql          0.7     0.0       0
```

## Log

```
2026-11-24T20:04:53Z run 20261124T200244Z-v29-cf27: variant=v29-keys-as-text data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T20:05:02Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T20:05:12Z F64: v29-keys-as-text is 8a2beb05-98b9-4e44-92de-799777abce23, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T20:05:40Z F64: model size in memory before the refresh: 878.5 MB
2026-11-24T20:05:40Z F64: refresh started, request 7b2f3327-4eff-479e-9774-62ec1d64524f
2026-11-24T20:06:25Z F64: refresh refreshed (Completed) 
2026-11-24T20:06:26Z F64: monitoring database Monitoring KQL database
2026-11-24T20:08:01Z F64: ExecutionMetrics event found
2026-11-24T20:08:19Z F64: model size in memory right after the refresh: 141.9 MB
```
