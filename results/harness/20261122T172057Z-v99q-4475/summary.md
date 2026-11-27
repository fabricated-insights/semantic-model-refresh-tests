# Harness run 20261122T172057Z-v99q-4475

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: c8749a9b-07ff-48cc-8d23-17de39fe8879
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,435 MB, Power Query 3,201 MB, duration 2 min, CPU 269 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 5a1d55d5-5eb8-4d9c-a6c7-2c4542803196, 2026-11-22T17:25:26.88 to 2026-11-22T17:27:42.543, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-api data-1m-v1: refreshed, peak 3,479 MB (2026-11-22T17:20:06Z).
  - Peak change: -44 MB (-1.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 3,435 MB vs 1,860 MB (+1,575 MB), Power Query 3,201 MB vs 1,844 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 162 MB. The refresh may use the SKU maximum minus this: 25,438 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,904 MB: OVER (118%); F16 4,958 MB: fits (69%); F32 10,078 MB: fits (34%); F64 25,438 MB: fits (14%); PPU 102,238 MB: fits (3%); F2-csv 2,904 MB: OVER (118%); F2-sql 2,904 MB: OVER (118%); F64-NE 25,438 MB: fits (14%); F64-NE-csv 25,438 MB: fits (14%); F64-NE-api 25,438 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        124.9     0.2       0
                         Customer Stats.Customer Stats       TabularRefresh        120.9     2.2       0
                         Customer Stats.Customer Stats           ExecuteSql        102.5     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         60.6    20.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         56.8    20.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         56.3    19.9 2349091
                         Customer Stats.Customer Stats              Process         18.2     2.1       0
                         Customer Stats.Customer Stats             ReadData         17.7     1.8  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.3     9.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.0     7.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.5     1.8       0
                                Sales.Sales Line Label       TabularRefresh          5.4     5.3       0
```

## Log

```
2026-11-22T17:23:09Z run 20261122T172057Z-v99q-4475: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T17:23:12Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T17:23:32Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (17 files)
2026-11-22T17:25:03Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T17:25:03Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T17:25:26Z F64-NE-api: model size in memory before the refresh: 162.1 MB
2026-11-22T17:25:27Z F64-NE-api: refresh started, request 5a1d55d5-5eb8-4d9c-a6c7-2c4542803196
2026-11-22T17:28:07Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T17:28:07Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T17:29:42Z F64-NE-api: ExecutionMetrics event found
2026-11-22T17:30:01Z F64-NE-api: model size in memory right after the refresh: 162.1 MB
```
