# Harness run 20261122T052038Z-v18-c057

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: d79318f8-bebb-4328-9686-95b5da8cc01b
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,301 MB, Power Query 2,714 MB, duration 10 min, CPU 1,159 s, rows 25,507,430, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 7c245c1f-8c9f-4bd9-b7a2-0d85e961bcf9, 2026-11-22T05:25:24.86 to 2026-11-22T05:35:59.253, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64-NE-api data-10m-v1: refreshed, peak 1,085 MB (2026-11-22T05:20:15Z).
  - Peak change: +2,216 MB (+204.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T03:34:53Z): peak 3,301 MB vs 1,092 MB (+2,209 MB), Power Query 2,714 MB vs 992 MB, model 778 MB vs 783 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: OVER (140%); F16 4,420 MB: fits (75%); F32 9,540 MB: fits (35%); F64 24,900 MB: fits (13%); PPU 101,700 MB: fits (3%); F2-csv 2,366 MB: OVER (140%); F2-sql 2,366 MB: OVER (140%); F64-NE 24,900 MB: fits (13%); F64-NE-csv 24,900 MB: fits (13%); F64-NE-api 24,900 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  37127252-994e-449c-81a8-0167affba946 TabularSequencePoint        614.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        604.8   184.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        599.2   184.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        596.0   184.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        148.1   160.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        146.2   146.1        0
                 Store Year Summary.Store Year Summary       TabularRefresh         93.6     0.1        0
                 Store Year Summary.Store Year Summary           ExecuteSql         92.9     0.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         55.0    25.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         49.0    25.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         45.0    24.5  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.2    17.5        0
```

## Log

```
2026-11-22T05:22:51Z run 20261122T052038Z-v18-c057: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T05:22:54Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T05:23:28Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (13 files)
2026-11-22T05:25:00Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T05:25:00Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T05:25:24Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-22T05:25:24Z F64-NE-api: refresh started, request 7c245c1f-8c9f-4bd9-b7a2-0d85e961bcf9
2026-11-22T05:36:06Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T05:36:06Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T05:36:56Z F64-NE-api: ExecutionMetrics event found
2026-11-22T05:37:14Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
