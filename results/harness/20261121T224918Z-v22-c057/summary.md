# Harness run 20261121T224918Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: bc66b594-0e71-4b3b-88d0-a1329f38f87e
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,462 MB, Power Query 277 MB, duration 23 min, CPU 1,979 s, rows 215,266,320, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request e38c3bcb-c23d-4d02-a368-9098e677024d, 2026-11-21T22:54:45.453 to 2026-11-21T23:17:50.943, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-10m-v1: refreshed, peak 1,477 MB (2026-11-21T18:23:08Z).
  - Peak change: -15 MB (-1.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T22:48:17Z): peak 1,462 MB vs 1,090 MB (+372 MB), Power Query 277 MB vs 573 MB, model 1,030 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,038 MB. The refresh may use the SKU maximum minus this: 24,562 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,028 MB: fits (72%); F16 4,082 MB: fits (36%); F32 9,202 MB: fits (16%); F64 24,562 MB: fits (6%); PPU 101,362 MB: fits (1%); F2-csv 2,028 MB: fits (72%); F2-sql 2,028 MB: fits (72%); F64-NE 24,562 MB: fits (6%); F64-NE-csv 24,562 MB: fits (6%); F64-NE-api 24,562 MB: fits (6%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint       1362.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1283.3   219.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1278.2   219.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1274.9   219.7 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        108.5   129.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        106.1   106.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         73.5    28.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         68.8    27.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         64.5    27.4  1679846
                                Sales.Sales Line Label       TabularRefresh         57.8    57.5        0
                                   Sales.Customer Name       TabularRefresh         42.4    37.0        0
                         Sales.Customer Lifetime Sales       TabularRefresh         21.5    16.8        0
```

## Log

```
2026-11-21T22:52:05Z run 20261121T224918Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T22:52:09Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T22:52:43Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (12 files)
2026-11-21T22:54:15Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType csv
2026-11-21T22:54:15Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T22:54:45Z F64-NE-api: model size in memory before the refresh: 1038.1 MB
2026-11-21T22:54:45Z F64-NE-api: refresh started, request e38c3bcb-c23d-4d02-a368-9098e677024d
2026-11-21T23:17:59Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T23:17:59Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T23:19:35Z F64-NE-api: ExecutionMetrics event found
2026-11-21T23:21:46Z F64-NE-api: model size in memory right after the refresh: 1030.5 MB
```
