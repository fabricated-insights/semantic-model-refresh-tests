# Harness run 20261122T144119Z-v99q-4475

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: b620b79a-862f-4672-8774-064121f7a860
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,491 MB, Power Query 3,257 MB, duration 2 min, CPU 248 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 4217fbfa-039a-4969-a9cd-f70203cd42e8, 2026-11-22T14:46:35.457 to 2026-11-22T14:48:31.53, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-api data-1m-v1: refreshed, peak 3,458 MB (2026-11-22T12:25:49Z).
  - Peak change: +33 MB (+1.0%).
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 3,491 MB vs 1,611 MB (+1,880 MB), Power Query 3,257 MB vs 1,592 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 127 MB. The refresh may use the SKU maximum minus this: 25,473 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,939 MB: OVER (119%); F16 4,993 MB: fits (70%); F32 10,113 MB: fits (35%); F64 25,473 MB: fits (14%); PPU 102,273 MB: fits (3%); F2-csv 2,939 MB: OVER (119%); F2-sql 2,939 MB: OVER (119%); F64-NE 25,473 MB: fits (14%); F64-NE-csv 25,473 MB: fits (14%); F64-NE-api 25,473 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        105.7     0.2       0
                         Customer Stats.Customer Stats       TabularRefresh        101.1     2.5       0
                         Customer Stats.Customer Stats           ExecuteSql         79.9     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         67.6    22.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         63.5    22.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         63.1    22.3 2349091
                         Customer Stats.Customer Stats              Process         20.7     2.4       0
                         Customer Stats.Customer Stats             ReadData         20.1     2.0  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.0    10.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.7     7.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.4     1.9       0
                                Sales.Sales Line Label       TabularRefresh          5.8     5.6       0
```

## Log

```
2026-11-22T14:43:53Z run 20261122T144119Z-v99q-4475: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T14:43:58Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T14:44:34Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (17 files)
2026-11-22T14:46:05Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T14:46:06Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T14:46:35Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-22T14:46:35Z F64-NE-api: refresh started, request 4217fbfa-039a-4969-a9cd-f70203cd42e8
2026-11-22T14:48:46Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T14:48:46Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T14:50:21Z F64-NE-api: ExecutionMetrics event found
2026-11-22T14:50:39Z F64-NE-api: model size in memory right after the refresh: 162.1 MB
```
