# Harness run 20261122T121805Z-v99q-4475

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 2fde5a79-9bcf-4356-abb6-b83c8b271541
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,458 MB, Power Query 3,231 MB, duration 2 min, CPU 270 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request 6ccd2cea-2def-4a82-a483-8760990cc42e, 2026-11-22T12:22:48.703 to 2026-11-22T12:24:57.86, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99q-customer-stats on F64-NE-api data-1m-v1: refreshed, peak 3,528 MB (2026-11-22T12:17:12Z).
  - Peak change: -70 MB (-2.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 3,458 MB vs 1,704 MB (+1,754 MB), Power Query 3,231 MB vs 1,680 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 162 MB. The refresh may use the SKU maximum minus this: 25,438 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,904 MB: OVER (119%); F16 4,958 MB: fits (70%); F32 10,078 MB: fits (34%); F64 25,438 MB: fits (14%); PPU 102,238 MB: fits (3%); F2-csv 2,904 MB: OVER (119%); F2-sql 2,904 MB: OVER (119%); F64-NE 25,438 MB: fits (14%); F64-NE-csv 25,438 MB: fits (14%); F64-NE-api 25,438 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        118.9     0.2       0
                                           Customer Stats.Customer Stats       TabularRefresh        114.8     2.5       0
                                           Customer Stats.Customer Stats           ExecuteSql         95.7     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         67.0    22.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         62.2    22.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         61.8    22.3 2349091
                                           Customer Stats.Customer Stats              Process         18.8     2.4       0
                                           Customer Stats.Customer Stats             ReadData         18.2     1.9  471482
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.0    10.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.8     7.8       0
                                                  Sales.Sales Line Label       TabularRefresh          6.2     5.9       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          5.8     0.7       0
```

## Log

```
2026-11-22T12:20:30Z run 20261122T121805Z-v99q-4475: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T12:20:32Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T12:20:52Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (17 files)
2026-11-22T12:22:23Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T12:22:23Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T12:22:48Z F64-NE-api: model size in memory before the refresh: 162.1 MB
2026-11-22T12:22:48Z F64-NE-api: refresh started, request 6ccd2cea-2def-4a82-a483-8760990cc42e
2026-11-22T12:24:59Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T12:24:59Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T12:25:48Z F64-NE-api: ExecutionMetrics event found
2026-11-22T12:25:50Z F64-NE-api: model size in memory right after the refresh: 162.1 MB
```
