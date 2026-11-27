# Harness run 20261121T180145Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: a2775f72-bc38-49e4-8bb4-daab61155b0e
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,477 MB, Power Query 933 MB, duration 15 min, CPU 1,487 s, rows 215,266,320, model 1,038 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 7eeed68a-b9df-42ef-882d-d8d14a0018f5, 2026-11-21T18:04:28.943 to 2026-11-21T18:19:49.95, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v22-dax-calc-columns on F64-NE-api data-10m-v1.
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T17:50:16Z): peak 1,477 MB vs 1,092 MB (+385 MB), Power Query 933 MB vs 604 MB, model 1,038 MB vs 783 MB.
- Model size in memory when the full refresh started: 98 MB. The refresh may use the SKU maximum minus this: 25,502 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,968 MB: fits (50%); F16 5,022 MB: fits (29%); F32 10,142 MB: fits (15%); F64 25,502 MB: fits (6%); PPU 102,302 MB: fits (1%); F2-csv 2,968 MB: fits (50%); F2-sql 2,968 MB: fits (50%); F64-NE 25,502 MB: fits (6%); F64-NE-csv 25,502 MB: fits (6%); F64-NE-api 25,502 MB: fits (6%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint        898.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        819.8   220.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        813.6   220.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        811.5   220.2 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        109.7   129.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        107.1   106.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         78.3    31.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         72.1    31.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         66.7    30.7  1679846
                                Sales.Sales Line Label       TabularRefresh         57.8    57.6        0
                                   Sales.Customer Name       TabularRefresh         40.5    35.1        0
                         Sales.Customer Lifetime Sales       TabularRefresh         20.7    16.0        0
```

## Log

```
2026-11-21T18:02:19Z run 20261121T180145Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T18:02:23Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T18:02:41Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (12 files)
2026-11-21T18:04:12Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T18:04:12Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T18:04:28Z F64-NE-api: model size in memory before the refresh: 97.8 MB
2026-11-21T18:04:29Z F64-NE-api: refresh started, request 7eeed68a-b9df-42ef-882d-d8d14a0018f5
2026-11-21T18:20:11Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T18:20:11Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T18:21:01Z F64-NE-api: ExecutionMetrics event found
2026-11-21T18:23:10Z F64-NE-api: model size in memory right after the refresh: 1038.1 MB
```
