# Harness run 20261122T165848Z-v99m-4475

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 86e21da4-b338-46b8-9fac-a446cf49b0d5
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 892 MB, Power Query 839 MB, duration 1 min, CPU 140 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request 84905260-2d3d-4164-9d97-9c4d225f7733, 2026-11-22T17:01:50.43 to 2026-11-22T17:03:14.75, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64-NE-api data-1m-v1: refreshed, peak 589 MB (2026-11-22T14:40:33Z).
  - Peak change: +303 MB (+51.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 892 MB vs 1,860 MB (-968 MB), Power Query 839 MB vs 1,844 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 101 MB. The refresh may use the SKU maximum minus this: 25,499 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,965 MB: fits (30%); F16 5,019 MB: fits (18%); F32 10,139 MB: fits (9%); F64 25,499 MB: fits (3%); PPU 102,299 MB: fits (1%); F2-csv 2,965 MB: fits (30%); F2-sql 2,965 MB: fits (30%); F64-NE 25,499 MB: fits (3%); F64-NE-csv 25,499 MB: fits (3%); F64-NE-api 25,499 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint         72.5     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         64.8    29.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         62.1    29.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         61.6    28.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.1    11.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          8.9     8.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.9     2.4       0
                                                  Sales.Sales Line Label       TabularRefresh          5.5     5.2       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.8     0.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.4     2.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          3.3     2.2  104990
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          3.0     0.2       0
```

## Log

```
2026-11-22T16:59:22Z run 20261122T165848Z-v99m-4475: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T16:59:25Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T17:00:00Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (16 files)
2026-11-22T17:01:31Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T17:01:32Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T17:01:50Z F64-NE-api: model size in memory before the refresh: 101.3 MB
2026-11-22T17:01:50Z F64-NE-api: refresh started, request 84905260-2d3d-4164-9d97-9c4d225f7733
2026-11-22T17:03:30Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T17:03:31Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T17:05:06Z F64-NE-api: ExecutionMetrics event found
2026-11-22T17:05:08Z F64-NE-api: model size in memory right after the refresh: 136.1 MB
```
