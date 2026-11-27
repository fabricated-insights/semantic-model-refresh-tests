# Harness run 20261122T171113Z-v99q-4475

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: fadc9653-c3a4-47f9-b9eb-2dddfb919042
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,479 MB, Power Query 3,245 MB, duration 2 min, CPU 260 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 30ee82f7-5544-4c98-b9e9-a5b702b938f8, 2026-11-22T17:16:03.707 to 2026-11-22T17:18:09, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-api data-1m-v1: refreshed, peak 3,420 MB (2026-11-22T14:57:28Z).
  - Peak change: +59 MB (+1.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 3,479 MB vs 1,860 MB (+1,619 MB), Power Query 3,245 MB vs 1,844 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 127 MB. The refresh may use the SKU maximum minus this: 25,473 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,939 MB: OVER (118%); F16 4,993 MB: fits (70%); F32 10,113 MB: fits (34%); F64 25,473 MB: fits (14%); PPU 102,273 MB: fits (3%); F2-csv 2,939 MB: OVER (118%); F2-sql 2,939 MB: OVER (118%); F64-NE 25,473 MB: fits (14%); F64-NE-csv 25,473 MB: fits (14%); F64-NE-api 25,473 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        115.8     0.2       0
                         Customer Stats.Customer Stats       TabularRefresh        112.7     2.4       0
                         Customer Stats.Customer Stats           ExecuteSql         96.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         66.2    23.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         63.6    23.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         63.2    22.9 2349091
                         Customer Stats.Customer Stats              Process         15.7     2.3       0
                         Customer Stats.Customer Stats             ReadData         15.1     1.9  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.2     9.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.9     6.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.3     1.9       0
                                Sales.Sales Line Label       TabularRefresh          5.3     5.0       0
```

## Log

```
2026-11-22T17:13:28Z run 20261122T171113Z-v99q-4475: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T17:13:31Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T17:14:07Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (17 files)
2026-11-22T17:15:38Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T17:15:38Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T17:16:03Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-22T17:16:03Z F64-NE-api: refresh started, request 30ee82f7-5544-4c98-b9e9-a5b702b938f8
2026-11-22T17:18:14Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T17:18:14Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T17:19:49Z F64-NE-api: ExecutionMetrics event found
2026-11-22T17:20:07Z F64-NE-api: model size in memory right after the refresh: 162.1 MB
```
