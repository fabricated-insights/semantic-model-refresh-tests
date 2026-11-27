# Harness run 20261122T145104Z-v99q-4475

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 5bacc994-09b0-4f8b-95d9-1a5944db76d7
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,420 MB, Power Query 3,192 MB, duration 2 min, CPU 245 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 46075048-8ca9-4ccc-99f8-5213cd3703ac, 2026-11-22T14:53:41.863 to 2026-11-22T14:55:42.637, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-api data-1m-v1: refreshed, peak 3,491 MB (2026-11-22T14:50:38Z).
  - Peak change: -71 MB (-2.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 3,420 MB vs 1,611 MB (+1,809 MB), Power Query 3,192 MB vs 1,592 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 162 MB. The refresh may use the SKU maximum minus this: 25,438 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,904 MB: OVER (118%); F16 4,958 MB: fits (69%); F32 10,078 MB: fits (34%); F64 25,438 MB: fits (13%); PPU 102,238 MB: fits (3%); F2-csv 2,904 MB: OVER (118%); F2-sql 2,904 MB: OVER (118%); F64-NE 25,438 MB: fits (13%); F64-NE-csv 25,438 MB: fits (13%); F64-NE-api 25,438 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        108.3     0.2       0
                         Customer Stats.Customer Stats       TabularRefresh        103.9     2.3       0
                         Customer Stats.Customer Stats           ExecuteSql         86.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         63.4    21.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         62.0    21.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         61.6    21.7 2349091
                         Customer Stats.Customer Stats              Process         17.4     2.3       0
                         Customer Stats.Customer Stats             ReadData         16.8     1.8  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.9     9.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.7     7.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.9     1.7       0
                                Sales.Sales Line Label       TabularRefresh          5.7     5.4       0
```

## Log

```
2026-11-22T14:51:30Z run 20261122T145104Z-v99q-4475: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T14:51:33Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T14:51:52Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (17 files)
2026-11-22T14:53:23Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T14:53:23Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T14:53:41Z F64-NE-api: model size in memory before the refresh: 162.1 MB
2026-11-22T14:53:41Z F64-NE-api: refresh started, request 46075048-8ca9-4ccc-99f8-5213cd3703ac
2026-11-22T14:55:52Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T14:55:52Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T14:57:27Z F64-NE-api: ExecutionMetrics event found
2026-11-22T14:57:29Z F64-NE-api: model size in memory right after the refresh: 162.1 MB
```
