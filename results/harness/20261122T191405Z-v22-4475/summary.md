# Harness run 20261122T191405Z-v22-4475

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 72b3ff29-8e67-4ab6-844d-c74a0ea644be
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 816 MB, Power Query 510 MB, duration 1 min, CPU 133 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request 7b9a9d0b-073d-4c2e-8830-539dc4f17877, 2026-11-22T19:18:54.067 to 2026-11-22T19:20:15.677, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-1m-v1: refreshed, peak 983 MB (2026-11-22T16:45:25Z).
  - Peak change: -167 MB (-17.0%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 816 MB vs 1,860 MB (-1,044 MB), Power Query 510 MB vs 1,844 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 98 MB. The refresh may use the SKU maximum minus this: 25,502 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,968 MB: fits (27%); F16 5,022 MB: fits (16%); F32 10,142 MB: fits (8%); F64 25,502 MB: fits (3%); PPU 102,302 MB: fits (1%); F2-csv 2,968 MB: fits (27%); F2-sql 2,968 MB: fits (27%); F64-NE 25,502 MB: fits (3%); F64-NE-csv 25,502 MB: fits (3%); F64-NE-api 25,502 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         71.3     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         62.8    21.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         57.6    21.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         57.3    21.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.6     9.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          7.6     1.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.4     7.4       0
                                                  Sales.Sales Line Label       TabularRefresh          5.8     5.5       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          5.4     0.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          4.9     0.0       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          4.9     0.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          4.6     0.0       0
```

## Log

```
2026-11-22T19:16:19Z run 20261122T191405Z-v22-4475: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T19:16:22Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T19:16:57Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-22T19:18:28Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T19:18:29Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T19:18:53Z F64-NE-api: model size in memory before the refresh: 97.8 MB
2026-11-22T19:18:54Z F64-NE-api: refresh started, request 7b9a9d0b-073d-4c2e-8830-539dc4f17877
2026-11-22T19:20:34Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T19:20:34Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T19:22:09Z F64-NE-api: ExecutionMetrics event found
2026-11-22T19:22:27Z F64-NE-api: model size in memory right after the refresh: 132.6 MB
```
