# Harness run 20261122T142320Z-v99m-4475

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 52dc32ca-78fd-4e28-8094-0db58854594d
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 701 MB, Power Query 617 MB, duration 1 min, CPU 127 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request c6cc2132-542a-4dda-ac1d-aa85abc886b4, 2026-11-22T14:28:11 to 2026-11-22T14:29:31.247, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64-NE-api data-1m-v1: refreshed, peak 1,927 MB (2026-11-22T12:09:02Z).
  - Peak change: -1,226 MB (-63.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 701 MB vs 1,611 MB (-910 MB), Power Query 617 MB vs 1,592 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 101 MB. The refresh may use the SKU maximum minus this: 25,499 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,965 MB: fits (24%); F16 5,019 MB: fits (14%); F32 10,139 MB: fits (7%); F64 25,499 MB: fits (3%); PPU 102,299 MB: fits (1%); F2-csv 2,965 MB: fits (24%); F2-sql 2,965 MB: fits (24%); F64-NE 25,499 MB: fits (3%); F64-NE-csv 25,499 MB: fits (3%); F64-NE-api 25,499 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint         70.1     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         62.7    21.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         58.6    21.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         58.2    21.7 2349091
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          9.9     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc           ExecuteSql          9.6     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.7     9.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.6     1.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.4     7.4       0
                                                  Sales.Sales Line Label       TabularRefresh          5.7     5.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql          4.7     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          4.4     0.7       0
```

## Log

```
2026-11-22T14:25:34Z run 20261122T142320Z-v99m-4475: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T14:25:38Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T14:26:14Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (16 files)
2026-11-22T14:27:45Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T14:27:46Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T14:28:10Z F64-NE-api: model size in memory before the refresh: 101.3 MB
2026-11-22T14:28:11Z F64-NE-api: refresh started, request c6cc2132-542a-4dda-ac1d-aa85abc886b4
2026-11-22T14:29:51Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T14:29:51Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T14:31:26Z F64-NE-api: ExecutionMetrics event found
2026-11-22T14:31:28Z F64-NE-api: model size in memory right after the refresh: 136.1 MB
```
