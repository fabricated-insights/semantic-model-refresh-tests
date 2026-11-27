# Harness run 20261121T232229Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 367bfb04-5131-428d-9bd8-976281dd2149
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 2,231 MB, Power Query 1,708 MB, duration 11 min, CPU 1,260 s, rows 215,266,320, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request fd45ebb5-42b5-4c97-9072-008db2f74594, 2026-11-21T23:27:51.837 to 2026-11-21T23:39:44.717, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-10m-v1: refreshed, peak 1,462 MB (2026-11-21T23:21:43Z).
  - Peak change: +769 MB (+52.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T22:48:17Z): peak 2,231 MB vs 1,090 MB (+1,141 MB), Power Query 1,708 MB vs 573 MB, model 1,030 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 24,570 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,036 MB: OVER (110%); F16 4,090 MB: fits (55%); F32 9,210 MB: fits (24%); F64 24,570 MB: fits (9%); PPU 101,370 MB: fits (2%); F2-csv 2,036 MB: OVER (110%); F2-sql 2,036 MB: OVER (110%); F64-NE 24,570 MB: fits (9%); F64-NE-csv 24,570 MB: fits (9%); F64-NE-api 24,570 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint        687.6     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        599.3   213.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        588.5   213.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        585.7   213.2 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        108.2   127.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        105.6   105.5        0
                                Sales.Sales Line Label       TabularRefresh         63.1    62.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         52.9    29.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.9    29.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         42.2    28.9  1679846
                                   Sales.Customer Name       TabularRefresh         40.8    34.7        0
                         Sales.Customer Lifetime Sales       TabularRefresh         22.3    17.4        0
```

## Log

```
2026-11-21T23:25:14Z run 20261121T232229Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T23:25:16Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T23:25:51Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (12 files)
2026-11-21T23:27:22Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T23:27:22Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T23:27:51Z F64-NE-api: model size in memory before the refresh: 1030.5 MB
2026-11-21T23:27:52Z F64-NE-api: refresh started, request fd45ebb5-42b5-4c97-9072-008db2f74594
2026-11-21T23:40:04Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T23:40:04Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T23:41:40Z F64-NE-api: ExecutionMetrics event found
2026-11-21T23:43:50Z F64-NE-api: model size in memory right after the refresh: 1030.5 MB
```
