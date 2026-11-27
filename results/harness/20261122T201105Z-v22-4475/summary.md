# Harness run 20261122T201105Z-v22-4475

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 698e6031-22a4-46d0-a33f-2f23ac6aa835
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,613 MB, Power Query 1,572 MB, duration 23 min, CPU 2,000 s, rows 215,266,320, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 44be67c4-9000-402d-8a4d-3bf1bc2ba6f5, 2026-11-22T20:16:16.733 to 2026-11-22T20:39:42.24, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-10m-v1: refreshed, peak 1,457 MB (2026-11-22T04:48:39Z).
  - Peak change: +156 MB (+10.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 1,613 MB vs 1,659 MB (-46 MB), Power Query 1,572 MB vs 1,477 MB, model 1,030 MB vs 778 MB.
- Model size in memory when the full refresh started: 133 MB. The refresh may use the SKU maximum minus this: 25,467 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,933 MB: fits (55%); F16 4,987 MB: fits (32%); F32 10,107 MB: fits (16%); F64 25,467 MB: fits (6%); PPU 102,267 MB: fits (2%); F2-csv 2,933 MB: fits (55%); F2-sql 2,933 MB: fits (55%); F64-NE 25,467 MB: fits (6%); F64-NE-csv 25,467 MB: fits (6%); F64-NE-api 25,467 MB: fits (6%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint       1382.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1306.5   222.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1305.4   222.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1302.3   222.0 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        111.0   131.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        108.6   108.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         74.5    27.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         73.3    27.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         68.9    26.7  1679846
                                Sales.Sales Line Label       TabularRefresh         53.9    53.7        0
                                   Sales.Customer Name       TabularRefresh         42.1    36.7        0
                         Sales.Customer Lifetime Sales       TabularRefresh         20.4    15.3        0
```

## Log

```
2026-11-22T20:13:49Z run 20261122T201105Z-v22-4475: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T20:13:53Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T20:14:11Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (12 files)
2026-11-22T20:15:44Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T20:15:44Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T20:16:16Z F64-NE-api: model size in memory before the refresh: 132.6 MB
2026-11-22T20:16:16Z F64-NE-api: refresh started, request 44be67c4-9000-402d-8a4d-3bf1bc2ba6f5
2026-11-22T20:40:00Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T20:40:00Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T20:41:36Z F64-NE-api: ExecutionMetrics event found
2026-11-22T20:43:47Z F64-NE-api: model size in memory right after the refresh: 1030.5 MB
```
