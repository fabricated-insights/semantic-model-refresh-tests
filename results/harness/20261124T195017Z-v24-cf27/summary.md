# Harness run 20261124T195017Z-v24-cf27

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 86f1cc63-caf5-4ce4-8067-b4d3e4c0b176
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 661 MB, Power Query 397 MB, duration 1 min, CPU 55 s, rows 2,561,140, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 5b87e3fd-ca43-495f-98ec-9586ede4fecb, 2026-11-24T19:53:22.567 to 2026-11-24T19:54:05.267, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v24-bidirectional on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 24,974 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: fits (27%); F16 4,494 MB: fits (15%); F32 9,614 MB: fits (7%); F64 24,974 MB: fits (3%); PPU 101,774 MB: fits (1%); F2-csv 2,440 MB: fits (27%); F2-sql 2,440 MB: fits (27%); F64-NE 24,974 MB: fits (3%); F64-NE-csv 24,974 MB: fits (3%); F64-NE-api 24,974 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint         39.0     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         34.1    10.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         33.7    10.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         33.4    10.7 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.9     6.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.8     4.8       0
                                                                                       Commit          2.8     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.6     0.8       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.3     0.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     0.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.2     0.7  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be           ExecuteSql          0.9     0.0       0
```

## Log

```
2026-11-24T19:52:37Z run 20261124T195017Z-v24-cf27: variant=v24-bidirectional data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T19:52:47Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T19:52:55Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T19:53:22Z F64: model size in memory before the refresh: 625.7 MB
2026-11-24T19:53:22Z F64: refresh started, request 5b87e3fd-ca43-495f-98ec-9586ede4fecb
2026-11-24T19:54:08Z F64: refresh refreshed (Completed) 
2026-11-24T19:54:08Z F64: monitoring database Monitoring KQL database
2026-11-24T19:55:43Z F64: ExecutionMetrics event found
2026-11-24T19:55:45Z F64: model size in memory right after the refresh: 92.7 MB
```
