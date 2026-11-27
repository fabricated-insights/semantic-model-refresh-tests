# Harness run 20261121T190610Z-v23-c057

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 867aa473-2e1f-46a1-9cec-7bb3245dac33
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 13,071 MB, Power Query 232 MB, duration 17 min, CPU 1,704 s, rows 75,922,895, model 1,399 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 80119207-6aa4-4308-9ff9-f8b656e40d4c, 2026-11-21T19:08:36.14 to 2026-11-21T19:25:57.187, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v23-dax-calc-tables on F64-NE-api data-10m-v1.
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T17:50:16Z): peak 13,071 MB vs 1,092 MB (+11,979 MB), Power Query 232 MB vs 604 MB, model 1,399 MB vs 783 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (426%); F16 5,120 MB: OVER (255%); F32 10,240 MB: OVER (128%); F64 25,600 MB: fits (51%); PPU 102,400 MB: fits (13%); F2-csv 3,066 MB: OVER (426%); F2-sql 3,066 MB: OVER (426%); F64-NE 25,600 MB: fits (51%); F64-NE-csv 25,600 MB: fits (51%); F64-NE-api 25,600 MB: fits (51%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  be2a95ef-8bdc-4ba6-b841-ba3586d60351 TabularSequencePoint        998.4     2.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        815.7   203.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        812.7   203.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        810.4   203.7 23719935
                                 Sales Copy.Sales Copy       TabularRefresh        165.9   131.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        128.8   141.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        126.8   126.6        0
                                 Sales Copy.Sales Copy              Process        108.5   106.5        0
                                 Sales Copy.Sales Copy             ReadData        106.6   106.5 23719935
                           Sales Summary.Sales Summary       TabularRefresh         96.6    62.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         67.5    31.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         64.6    31.4        0
```

## Log

```
2026-11-21T19:06:38Z run 20261121T190610Z-v23-c057: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T19:06:40Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T19:06:47Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (16 files)
2026-11-21T19:08:19Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T19:08:19Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T19:08:36Z F64-NE-api: model size in memory before the refresh: 0.2 MB
2026-11-21T19:08:36Z F64-NE-api: refresh started, request 80119207-6aa4-4308-9ff9-f8b656e40d4c
2026-11-21T19:26:19Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T19:26:19Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T19:27:08Z F64-NE-api: ExecutionMetrics event found
2026-11-21T19:29:18Z F64-NE-api: model size in memory right after the refresh: 1398.7 MB
```
