# Harness run 20261122T053754Z-v18-c057

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: bd8902a0-c890-4242-a9d5-ced08ede9ecd
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,095 MB, Power Query 904 MB, duration 14 min, CPU 1,272 s, rows 25,507,430, model 786 MB (Backup step in SemanticModelLogs)
- Refresh request 36425ab9-75f4-4657-b045-8f1daec3a60c, 2026-11-22T05:42:55.487 to 2026-11-22T05:57:07.217, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64-NE-api data-10m-v1: refreshed, peak 3,301 MB (2026-11-22T05:37:13Z).
  - Peak change: -2,206 MB (-66.8%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T03:34:53Z): peak 1,095 MB vs 1,092 MB (+3 MB), Power Query 904 MB vs 992 MB, model 786 MB vs 783 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (46%); F16 4,420 MB: fits (25%); F32 9,540 MB: fits (11%); F64 24,900 MB: fits (4%); PPU 101,700 MB: fits (1%); F2-csv 2,366 MB: fits (46%); F2-sql 2,366 MB: fits (46%); F64-NE 24,900 MB: fits (4%); F64-NE-csv 24,900 MB: fits (4%); F64-NE-api 24,900 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec     Rows
                                    37127252-994e-449c-81a8-0167affba946 TabularSequencePoint        833.0     0.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        825.5   196.7        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        817.6   196.6        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        814.5   196.6 23719935
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        144.6   157.3        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        142.6   142.5        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         59.3    24.2        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.4    24.1        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         47.8    23.7  1679846
                                   Store Year Summary.Store Year Summary       TabularRefresh         16.6     0.1        0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh         12.6     0.6        0
                                   Store Year Summary.Store Year Summary           ExecuteSql         12.3     0.0        0
```

## Log

```
2026-11-22T05:40:21Z run 20261122T053754Z-v18-c057: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T05:40:23Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T05:40:58Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (13 files)
2026-11-22T05:42:29Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType sql
2026-11-22T05:42:29Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-22T05:42:55Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-22T05:42:55Z F64-NE-api: refresh started, request 36425ab9-75f4-4657-b045-8f1daec3a60c
2026-11-22T05:57:07Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T05:57:08Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T05:57:57Z F64-NE-api: ExecutionMetrics event found
2026-11-22T05:59:20Z F64-NE-api: model size in memory right after the refresh: 707.6 MB
```
