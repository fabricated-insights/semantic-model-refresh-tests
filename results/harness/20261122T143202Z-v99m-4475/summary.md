# Harness run 20261122T143202Z-v99m-4475

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: c9dd6d09-a493-4545-b27c-49213e00970d
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 589 MB, Power Query 234 MB, duration 1 min, CPU 121 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request d04a3a23-2b0c-40d8-bafd-298cd109122e, 2026-11-22T14:37:16.627 to 2026-11-22T14:38:33.607, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64-NE-api data-1m-v1: refreshed, peak 701 MB (2026-11-22T14:31:27Z).
  - Peak change: -112 MB (-16.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 589 MB vs 1,611 MB (-1,022 MB), Power Query 234 MB vs 1,592 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 136 MB. The refresh may use the SKU maximum minus this: 25,464 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,930 MB: fits (20%); F16 4,984 MB: fits (12%); F32 10,104 MB: fits (6%); F64 25,464 MB: fits (2%); PPU 102,264 MB: fits (1%); F2-csv 2,930 MB: fits (20%); F2-sql 2,930 MB: fits (20%); F64-NE 25,464 MB: fits (2%); F64-NE-csv 25,464 MB: fits (2%); F64-NE-api 25,464 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint         68.1     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         60.1    22.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         59.0    22.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         58.6    22.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.1     9.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.8     6.8       0
                                                  Sales.Sales Line Label       TabularRefresh          5.6     5.4       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.9     1.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.6     1.8       0
                                                     Sales.Customer Name       TabularRefresh          2.5     2.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.5     1.7  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.0     0.7       0
```

## Log

```
2026-11-22T14:34:41Z run 20261122T143202Z-v99m-4475: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T14:34:43Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T14:35:02Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-22T14:36:33Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T14:36:34Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T14:37:16Z F64-NE-api: model size in memory before the refresh: 136.1 MB
2026-11-22T14:37:16Z F64-NE-api: refresh started, request d04a3a23-2b0c-40d8-bafd-298cd109122e
2026-11-22T14:38:57Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T14:38:57Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T14:40:32Z F64-NE-api: ExecutionMetrics event found
2026-11-22T14:40:34Z F64-NE-api: model size in memory right after the refresh: 136.1 MB
```
