# Harness run 20261122T042654Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: c491359a-b894-4a6e-a548-b290474ee0d3
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,457 MB, Power Query 573 MB, duration 14 min, CPU 1,410 s, rows 215,266,320, model 1,036 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 89e55f22-08f9-483d-8887-c9715ff4455c, 2026-11-22T04:30:12.81 to 2026-11-22T04:44:34.06, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-10m-v1: refreshed, peak 2,256 MB (2026-11-22T04:26:16Z).
  - Peak change: -799 MB (-35.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T03:34:53Z): peak 1,457 MB vs 1,092 MB (+365 MB), Power Query 573 MB vs 992 MB, model 1,036 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 24,570 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,036 MB: fits (72%); F16 4,090 MB: fits (36%); F32 9,210 MB: fits (16%); F64 24,570 MB: fits (6%); PPU 101,370 MB: fits (1%); F2-csv 2,036 MB: fits (72%); F2-sql 2,036 MB: fits (72%); F64-NE 24,570 MB: fits (6%); F64-NE-csv 24,570 MB: fits (6%); F64-NE-api 24,570 MB: fits (6%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint        839.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        758.2   216.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        748.4   216.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        745.9   216.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        102.7   123.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        100.3   100.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         64.2    27.6        0
                                Sales.Sales Line Label       TabularRefresh         58.5    58.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         54.3    27.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         50.2    27.0  1679846
                                   Sales.Customer Name       TabularRefresh         42.7    37.2        0
                         Sales.Customer Lifetime Sales       TabularRefresh         22.0    16.9        0
```

## Log

```
2026-11-22T04:27:34Z run 20261122T042654Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T04:27:36Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T04:28:11Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (12 files)
2026-11-22T04:29:42Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType sql
2026-11-22T04:29:42Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-22T04:30:12Z F64-NE-api: model size in memory before the refresh: 1030.5 MB
2026-11-22T04:30:12Z F64-NE-api: refresh started, request 89e55f22-08f9-483d-8887-c9715ff4455c
2026-11-22T04:44:55Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T04:44:55Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T04:46:31Z F64-NE-api: ExecutionMetrics event found
2026-11-22T04:48:41Z F64-NE-api: model size in memory right after the refresh: 1036.0 MB
```
