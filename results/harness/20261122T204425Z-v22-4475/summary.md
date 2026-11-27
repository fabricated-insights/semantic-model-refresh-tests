# Harness run 20261122T204425Z-v22-4475

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: c412234c-e499-42bb-9fc7-3ebcc70b5962
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,714 MB, Power Query 1,407 MB, duration 12 min, CPU 1,297 s, rows 215,266,320, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request c9b3dfa1-8a54-48cd-8926-08feb11ade12, 2026-11-22T20:49:53.673 to 2026-11-22T21:01:58.393, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-10m-v1: refreshed, peak 1,613 MB (2026-11-22T20:43:45Z).
  - Peak change: +101 MB (+6.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 1,714 MB vs 1,659 MB (+55 MB), Power Query 1,407 MB vs 1,477 MB, model 1,030 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 24,570 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,036 MB: fits (84%); F16 4,090 MB: fits (42%); F32 9,210 MB: fits (19%); F64 24,570 MB: fits (7%); PPU 101,370 MB: fits (2%); F2-csv 2,036 MB: fits (84%); F2-sql 2,036 MB: fits (84%); F64-NE 24,570 MB: fits (7%); F64-NE-csv 24,570 MB: fits (7%); F64-NE-api 24,570 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint        698.8     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        622.2   216.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        609.7   216.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        607.0   216.0 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        110.1   131.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        107.6   107.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         61.9    32.9        0
                                Sales.Sales Line Label       TabularRefresh         55.1    54.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         54.8    32.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         50.1    32.3  1679846
                                   Sales.Customer Name       TabularRefresh         42.4    36.9        0
                         Sales.Customer Lifetime Sales       TabularRefresh         20.7    15.8        0
```

## Log

```
2026-11-22T20:47:13Z run 20261122T204425Z-v22-4475: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T20:47:16Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T20:47:51Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (12 files)
2026-11-22T20:49:22Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T20:49:22Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T20:49:53Z F64-NE-api: model size in memory before the refresh: 1030.5 MB
2026-11-22T20:49:53Z F64-NE-api: refresh started, request c9b3dfa1-8a54-48cd-8926-08feb11ade12
2026-11-22T21:02:05Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T21:02:05Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T21:03:41Z F64-NE-api: ExecutionMetrics event found
2026-11-22T21:05:52Z F64-NE-api: model size in memory right after the refresh: 1030.5 MB
```
