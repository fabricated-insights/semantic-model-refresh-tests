# Harness run 20261122T163739Z-v22-4475

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: c5d40ade-b0e9-4983-9b34-49becdeca2c0
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 983 MB, Power Query 911 MB, duration 1 min, CPU 124 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request cfe42890-e4e8-4cce-bf50-06fdcccdfe8d, 2026-11-22T16:42:08.2 to 2026-11-22T16:43:25.747, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-1m-v1: refreshed, peak 751 MB (2026-11-22T16:37:00Z).
  - Peak change: +232 MB (+30.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 983 MB vs 1,611 MB (-628 MB), Power Query 911 MB vs 1,592 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 133 MB. The refresh may use the SKU maximum minus this: 25,467 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,933 MB: fits (34%); F16 4,987 MB: fits (20%); F32 10,107 MB: fits (10%); F64 25,467 MB: fits (4%); PPU 102,267 MB: fits (1%); F2-csv 2,933 MB: fits (34%); F2-sql 2,933 MB: fits (34%); F64-NE 25,467 MB: fits (4%); F64-NE-csv 25,467 MB: fits (4%); F64-NE-api 25,467 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         67.9     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         59.8    20.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         57.8    20.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         57.3    20.4 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.0     9.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.7     7.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.7     1.9       0
                                Sales.Sales Line Label       TabularRefresh          5.4     5.1       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          3.6     0.1       0
  Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          3.5     0.2       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc           ExecuteSql          3.2     0.0       0
  Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18           ExecuteSql          3.0     0.0       0
```

## Log

```
2026-11-22T16:39:48Z run 20261122T163739Z-v22-4475: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T16:39:53Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T16:40:11Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-22T16:41:42Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T16:41:42Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T16:42:08Z F64-NE-api: model size in memory before the refresh: 132.6 MB
2026-11-22T16:42:08Z F64-NE-api: refresh started, request cfe42890-e4e8-4cce-bf50-06fdcccdfe8d
2026-11-22T16:43:48Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T16:43:48Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T16:45:24Z F64-NE-api: ExecutionMetrics event found
2026-11-22T16:45:26Z F64-NE-api: model size in memory right after the refresh: 132.6 MB
```
