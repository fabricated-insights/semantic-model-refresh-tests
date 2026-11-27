# Harness run 20261122T120204Z-v99m-4475

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 7aa8934e-974a-4c8d-b79b-8e424b0b44b0
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,927 MB, Power Query 1,903 MB, duration 1 min, CPU 122 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request e5e67831-e66f-4a8c-b0ba-816a502b3825, 2026-11-22T12:05:46.16 to 2026-11-22T12:07:06.407, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64-NE-api data-1m-v1: refreshed, peak 756 MB (2026-11-22T12:01:10Z).
  - Peak change: +1,171 MB (+154.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 1,927 MB vs 1,704 MB (+223 MB), Power Query 1,903 MB vs 1,680 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 136 MB. The refresh may use the SKU maximum minus this: 25,464 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,930 MB: fits (66%); F16 4,984 MB: fits (39%); F32 10,104 MB: fits (19%); F64 25,464 MB: fits (8%); PPU 102,264 MB: fits (2%); F2-csv 2,930 MB: fits (66%); F2-sql 2,930 MB: fits (66%); F64-NE 25,464 MB: fits (8%); F64-NE-csv 25,464 MB: fits (8%); F64-NE-api 25,464 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint         70.2     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         61.7    21.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         60.0    20.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         59.6    20.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.0    10.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.7     7.7       0
                                                  Sales.Sales Line Label       TabularRefresh          5.9     5.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.4     1.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.0     1.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.8     1.8  104990
                                                     Sales.Customer Name       TabularRefresh          2.3     1.9       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.8     0.8       0
```

## Log

```
2026-11-22T12:03:11Z run 20261122T120204Z-v99m-4475: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T12:03:14Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T12:03:33Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-22T12:05:04Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T12:05:05Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T12:05:46Z F64-NE-api: model size in memory before the refresh: 136.1 MB
2026-11-22T12:05:46Z F64-NE-api: refresh started, request e5e67831-e66f-4a8c-b0ba-816a502b3825
2026-11-22T12:07:26Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T12:07:26Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T12:09:01Z F64-NE-api: ExecutionMetrics event found
2026-11-22T12:09:03Z F64-NE-api: model size in memory right after the refresh: 136.1 MB
```
