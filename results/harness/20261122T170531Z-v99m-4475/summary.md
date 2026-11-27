# Harness run 20261122T170531Z-v99m-4475

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: e78c060a-1341-43e0-b6a5-384b7fbfa80a
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,130 MB, Power Query 1,112 MB, duration 1 min, CPU 136 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request e59c9494-4b38-480f-94d8-d8ba296158f2, 2026-11-22T17:08:16.29 to 2026-11-22T17:09:39.607, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64-NE-api data-1m-v1: refreshed, peak 892 MB (2026-11-22T17:05:07Z).
  - Peak change: +238 MB (+26.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 1,130 MB vs 1,860 MB (-730 MB), Power Query 1,112 MB vs 1,844 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 136 MB. The refresh may use the SKU maximum minus this: 25,464 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,930 MB: fits (39%); F16 4,984 MB: fits (23%); F32 10,104 MB: fits (11%); F64 25,464 MB: fits (4%); PPU 102,264 MB: fits (1%); F2-csv 2,930 MB: fits (39%); F2-sql 2,930 MB: fits (39%); F64-NE 25,464 MB: fits (4%); F64-NE-csv 25,464 MB: fits (4%); F64-NE-api 25,464 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint         72.3     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         65.2    25.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         62.9    24.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         62.5    24.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.3    11.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.0     9.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.1     2.3       0
                                                  Sales.Sales Line Label       TabularRefresh          5.6     5.4       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          4.1     0.8       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          3.3     0.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.1     2.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.9     2.1  104990
```

## Log

```
2026-11-22T17:06:04Z run 20261122T170531Z-v99m-4475: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T17:06:07Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T17:06:26Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-22T17:07:58Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T17:07:58Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T17:08:16Z F64-NE-api: model size in memory before the refresh: 136.1 MB
2026-11-22T17:08:16Z F64-NE-api: refresh started, request e59c9494-4b38-480f-94d8-d8ba296158f2
2026-11-22T17:09:56Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T17:09:57Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T17:10:46Z F64-NE-api: ExecutionMetrics event found
2026-11-22T17:10:47Z F64-NE-api: model size in memory right after the refresh: 136.1 MB
```
