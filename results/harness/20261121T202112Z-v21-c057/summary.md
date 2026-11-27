# Harness run 20261121T202112Z-v21-c057

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: f99edb6f-2ad1-4264-86e5-8c2c8a54cec7
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 25,255 MB, Power Query 24,109 MB, duration 26 min, CPU 3,433 s, rows 31,441,689, model 954 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request b799cadb-05a1-4b3a-85cb-d317faa185d9, 2026-11-21T20:26:22.287 to 2026-11-21T20:52:43.95, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v21-pq-group-by on F64-NE-api data-10m-v1.
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T17:50:16Z): peak 25,255 MB vs 1,092 MB (+24,163 MB), Power Query 24,109 MB vs 604 MB, model 954 MB vs 783 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (849%); F16 5,028 MB: OVER (502%); F32 10,148 MB: OVER (249%); F64 25,508 MB: fits (99%); PPU 102,308 MB: fits (25%); F2-csv 2,974 MB: OVER (849%); F2-sql 2,974 MB: OVER (849%); F64-NE 25,508 MB: fits (99%); F64-NE-csv 25,508 MB: fits (99%); F64-NE-api 25,508 MB: fits (99%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  43d9dae7-d39b-401d-83c8-505ef41c8c56 TabularSequencePoint       1557.7     0.1        0
                         Customer Stats.Customer Stats       TabularRefresh       1542.1    26.3        0
                         Customer Stats.Customer Stats           ExecuteSql       1357.1     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        826.8   213.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        826.5   213.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        822.2   213.0 23719935
                         Customer Stats.Customer Stats              Process        184.1    26.2        0
                         Customer Stats.Customer Stats             ReadData        183.4    25.8  5934849
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        165.2   180.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        163.0   162.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         72.0    28.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         62.3    28.1        0
```

## Log

```
2026-11-21T20:24:02Z run 20261121T202112Z-v21-c057: variant=v21-pq-group-by data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T20:24:04Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T20:24:23Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (13 files)
2026-11-21T20:25:54Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T20:25:54Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T20:26:22Z F64-NE-api: model size in memory before the refresh: 92.1 MB
2026-11-21T20:26:22Z F64-NE-api: refresh started, request b799cadb-05a1-4b3a-85cb-d317faa185d9
2026-11-21T20:53:06Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T20:53:06Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T20:54:41Z F64-NE-api: ExecutionMetrics event found
2026-11-21T20:56:51Z F64-NE-api: model size in memory right after the refresh: 954.5 MB
```
