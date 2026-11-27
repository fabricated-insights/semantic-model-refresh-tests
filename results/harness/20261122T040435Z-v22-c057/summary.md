# Harness run 20261122T040435Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 5fd6251f-915b-4d9a-9cc9-71243b7ab1ba
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 2,256 MB, Power Query 1,737 MB, duration 11 min, CPU 1,282 s, rows 215,266,320, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request f2b043ed-62af-47a1-9f07-471f2a49c8ef, 2026-11-22T04:10:49.6 to 2026-11-22T04:22:25.62, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-10m-v1: refreshed, peak 1,455 MB (2026-11-22T00:08:16Z).
  - Peak change: +801 MB (+55.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T03:34:53Z): peak 2,256 MB vs 1,092 MB (+1,164 MB), Power Query 1,737 MB vs 992 MB, model 1,030 MB vs 783 MB.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 24,570 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,036 MB: OVER (111%); F16 4,090 MB: fits (55%); F32 9,210 MB: fits (24%); F64 24,570 MB: fits (9%); PPU 101,370 MB: fits (2%); F2-csv 2,036 MB: OVER (111%); F2-sql 2,036 MB: OVER (111%); F64-NE 24,570 MB: fits (9%); F64-NE-csv 24,570 MB: fits (9%); F64-NE-api 24,570 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint        672.5     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        593.0   223.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        583.4   223.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        580.4   223.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        124.9   146.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        122.4   122.4        0
                                Sales.Sales Line Label       TabularRefresh         57.6    57.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         56.1    28.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.0    28.5        0
                                   Sales.Customer Name       TabularRefresh         42.7    37.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.7    28.0  1679846
                         Sales.Customer Lifetime Sales       TabularRefresh         22.7    17.6        0
```

## Log

```
2026-11-22T04:08:11Z run 20261122T040435Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T04:08:13Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T04:08:47Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (12 files)
2026-11-22T04:10:19Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T04:10:19Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T04:10:49Z F64-NE-api: model size in memory before the refresh: 1030.5 MB
2026-11-22T04:10:49Z F64-NE-api: refresh started, request f2b043ed-62af-47a1-9f07-471f2a49c8ef
2026-11-22T04:22:31Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T04:22:32Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T04:24:07Z F64-NE-api: ExecutionMetrics event found
2026-11-22T04:26:18Z F64-NE-api: model size in memory right after the refresh: 1030.5 MB
```
