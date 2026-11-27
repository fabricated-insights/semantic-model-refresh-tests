# Harness run 20261121T234407Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 88579fea-19e4-49d1-b6ad-1a086969ab6d
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,455 MB, Power Query 571 MB, duration 15 min, CPU 1,460 s, rows 215,266,320, model 1,037 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request b73ac91e-9bb1-4ea5-af66-f73400b6445a, 2026-11-21T23:49:18.517 to 2026-11-22T00:04:22.423, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-10m-v1: refreshed, peak 2,231 MB (2026-11-21T23:43:48Z).
  - Peak change: -776 MB (-34.8%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T22:48:17Z): peak 1,455 MB vs 1,090 MB (+365 MB), Power Query 571 MB vs 573 MB, model 1,037 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 24,570 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,036 MB: fits (71%); F16 4,090 MB: fits (36%); F32 9,210 MB: fits (16%); F64 24,570 MB: fits (6%); PPU 101,370 MB: fits (1%); F2-csv 2,036 MB: fits (71%); F2-sql 2,036 MB: fits (71%); F64-NE 24,570 MB: fits (6%); F64-NE-csv 24,570 MB: fits (6%); F64-NE-api 24,570 MB: fits (6%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint        880.3     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        792.3   217.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        783.4   217.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        781.5   217.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        100.1   119.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         97.5    97.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         65.7    28.6        0
                                Sales.Sales Line Label       TabularRefresh         63.0    62.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         56.8    28.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         52.9    28.0  1679846
                                   Sales.Customer Name       TabularRefresh         46.1    40.1        0
                         Sales.Customer Lifetime Sales       TabularRefresh         23.9    17.9        0
```

## Log

```
2026-11-21T23:46:23Z run 20261121T234407Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T23:46:27Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T23:47:01Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (12 files)
2026-11-21T23:48:33Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T23:48:34Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T23:49:18Z F64-NE-api: model size in memory before the refresh: 1030.5 MB
2026-11-21T23:49:18Z F64-NE-api: refresh started, request b73ac91e-9bb1-4ea5-af66-f73400b6445a
2026-11-22T00:04:31Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T00:04:31Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T00:06:07Z F64-NE-api: ExecutionMetrics event found
2026-11-22T00:08:19Z F64-NE-api: model size in memory right after the refresh: 1036.9 MB
```
