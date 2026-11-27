# Harness run 20261123T030944Z-v22-4475

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 662c7061-4e35-4153-a872-eb198af43f7b
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,458 MB, Power Query 385 MB, duration 23 min, CPU 2,015 s, rows 215,266,320, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request b1d8dca1-078b-4d4f-98fa-3e503a604ce9, 2026-11-23T03:14:53.787 to 2026-11-23T03:38:32.233, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-10m-v1: refreshed, peak 1,714 MB (2026-11-22T21:05:49Z).
  - Peak change: -256 MB (-14.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 1,458 MB vs 1,659 MB (-201 MB), Power Query 385 MB vs 1,477 MB, model 1,030 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 24,570 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,036 MB: fits (72%); F16 4,090 MB: fits (36%); F32 9,210 MB: fits (16%); F64 24,570 MB: fits (6%); PPU 101,370 MB: fits (1%); F2-csv 2,036 MB: fits (72%); F2-sql 2,036 MB: fits (72%); F64-NE 24,570 MB: fits (6%); F64-NE-csv 24,570 MB: fits (6%); F64-NE-api 24,570 MB: fits (6%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint       1392.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1308.6   220.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1307.1   220.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1304.5   220.3 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        111.3   131.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        108.8   108.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         76.0    28.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         74.5    28.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         70.1    28.0  1679846
                                Sales.Sales Line Label       TabularRefresh         59.8    59.3        0
                                   Sales.Customer Name       TabularRefresh         44.6    38.4        0
                         Sales.Customer Lifetime Sales       TabularRefresh         21.3    16.1        0
```

## Log

```
2026-11-23T03:11:59Z run 20261123T030944Z-v22-4475: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-23T03:12:02Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-23T03:12:37Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (12 files)
2026-11-23T03:14:09Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType csv
2026-11-23T03:14:09Z F64-NE-api: SQL source bound to the shared connection
2026-11-23T03:14:53Z F64-NE-api: model size in memory before the refresh: 1030.5 MB
2026-11-23T03:14:53Z F64-NE-api: refresh started, request b1d8dca1-078b-4d4f-98fa-3e503a604ce9
2026-11-23T03:38:37Z F64-NE-api: refresh refreshed (Completed) 
2026-11-23T03:38:37Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-23T03:40:13Z F64-NE-api: ExecutionMetrics event found
2026-11-23T03:42:23Z F64-NE-api: model size in memory right after the refresh: 1030.5 MB
```
