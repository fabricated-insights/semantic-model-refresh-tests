# Harness run 20261122T003626Z-v18-c057

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 781862a2-9521-4abd-925d-8bd98ef831f1
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,487 MB, Power Query 2,900 MB, duration 9 min, CPU 1,067 s, rows 25,507,430, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 7911a3dd-26ac-45fb-8ae3-67e2b9e432cc, 2026-11-22T00:39:36.773 to 2026-11-22T00:49:01.393, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64-NE-api data-10m-v1: refreshed, peak 4,020 MB (2026-11-22T00:35:35Z).
  - Peak change: -533 MB (-13.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T22:48:17Z): peak 3,487 MB vs 1,090 MB (+2,397 MB), Power Query 2,900 MB vs 573 MB, model 778 MB vs 783 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: OVER (147%); F16 4,420 MB: fits (79%); F32 9,540 MB: fits (37%); F64 24,900 MB: fits (14%); PPU 101,700 MB: fits (3%); F2-csv 2,366 MB: OVER (147%); F2-sql 2,366 MB: OVER (147%); F64-NE 24,900 MB: fits (14%); F64-NE-csv 24,900 MB: fits (14%); F64-NE-api 24,900 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  37127252-994e-449c-81a8-0167affba946 TabularSequencePoint        547.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        540.6   179.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        532.6   178.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        529.5   178.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        142.6   155.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        140.9   140.8        0
                 Store Year Summary.Store Year Summary       TabularRefresh         85.5     0.1        0
                 Store Year Summary.Store Year Summary           ExecuteSql         84.9     0.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         47.9    24.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.1    24.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.1    24.2  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.0    17.4        0
```

## Log

```
2026-11-22T00:37:09Z run 20261122T003626Z-v18-c057: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T00:37:12Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T00:37:46Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (13 files)
2026-11-22T00:39:18Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType parquet
2026-11-22T00:39:18Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T00:39:36Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-22T00:39:36Z F64-NE-api: refresh started, request 7911a3dd-26ac-45fb-8ae3-67e2b9e432cc
2026-11-22T00:49:18Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T00:49:18Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T00:50:08Z F64-NE-api: ExecutionMetrics event found
2026-11-22T00:51:14Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
