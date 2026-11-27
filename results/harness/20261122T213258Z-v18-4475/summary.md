# Harness run 20261122T213258Z-v18-4475

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 5217cabb-60be-4dee-ae9e-58fc76f6aa56
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,663 MB, Power Query 3,080 MB, duration 9 min, CPU 1,083 s, rows 25,507,430, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request df8be9a9-cca2-4a29-a671-bf2cdcd387d5, 2026-11-22T21:37:45.223 to 2026-11-22T21:47:23.853, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64-NE-api data-10m-v1: refreshed, peak 1,775 MB (2026-11-22T21:32:13Z).
  - Peak change: +1,888 MB (+106.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 3,663 MB vs 1,659 MB (+2,004 MB), Power Query 3,080 MB vs 1,477 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: OVER (155%); F16 4,420 MB: fits (83%); F32 9,540 MB: fits (38%); F64 24,900 MB: fits (15%); PPU 101,700 MB: fits (4%); F2-csv 2,366 MB: OVER (155%); F2-sql 2,366 MB: OVER (155%); F64-NE 24,900 MB: fits (15%); F64-NE-csv 24,900 MB: fits (15%); F64-NE-api 24,900 MB: fits (15%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  37127252-994e-449c-81a8-0167affba946 TabularSequencePoint        556.6     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        549.0   180.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        540.1   180.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        537.9   180.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        144.6   157.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        142.9   142.8        0
                 Store Year Summary.Store Year Summary       TabularRefresh         87.9     0.1        0
                 Store Year Summary.Store Year Summary           ExecuteSql         87.2     0.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.2    24.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.2    24.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.7    24.3  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.7    17.2        0
```

## Log

```
2026-11-22T21:35:12Z run 20261122T213258Z-v18-4475: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T21:35:14Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T21:35:48Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (13 files)
2026-11-22T21:37:20Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T21:37:20Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T21:37:45Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-22T21:37:45Z F64-NE-api: refresh started, request df8be9a9-cca2-4a29-a671-bf2cdcd387d5
2026-11-22T21:47:26Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T21:47:27Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T21:49:02Z F64-NE-api: ExecutionMetrics event found
2026-11-22T21:49:05Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
