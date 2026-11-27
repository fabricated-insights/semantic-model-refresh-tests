# Harness run 20261121T173604Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: ea2ffd57-617e-499e-b813-7cf1bacc5efa
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,092 MB, Power Query 604 MB, duration 10 min, CPU 899 s, rows 25,506,840, model 783 MB (Backup step in SemanticModelLogs)
- Refresh request c67be7c5-ab72-4f25-89ab-c59521fe1d5a, 2026-11-21T17:38:29.003 to 2026-11-21T17:48:16.96, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v00-baseline on F64-NE-api data-10m-v1.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (36%); F16 5,054 MB: fits (22%); F32 10,174 MB: fits (11%); F64 25,534 MB: fits (4%); PPU 102,334 MB: fits (1%); F2-csv 3,000 MB: fits (36%); F2-sql 3,000 MB: fits (36%); F64-NE 25,534 MB: fits (4%); F64-NE-csv 25,534 MB: fits (4%); F64-NE-api 25,534 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec     Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        571.4     0.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        565.4   142.8        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        555.6   142.8        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        553.5   142.8 23719935
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        111.5   122.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        110.1   110.0        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         56.7    20.3        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         47.1    20.3        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         43.5    19.9  1679846
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh         17.7     0.5        0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh         17.3     0.1        0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh         17.3     0.0        0
```

## Log

```
2026-11-21T17:36:28Z run 20261121T173604Z-v00-c057: variant=v00-baseline data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T17:36:31Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T17:36:41Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (12 files)
2026-11-21T17:38:12Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T17:38:12Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T17:38:28Z F64-NE-api: model size in memory before the refresh: 66.2 MB
2026-11-21T17:38:29Z F64-NE-api: refresh started, request c67be7c5-ab72-4f25-89ab-c59521fe1d5a
2026-11-21T17:48:40Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T17:48:40Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T17:50:15Z F64-NE-api: ExecutionMetrics event found
2026-11-21T17:50:18Z F64-NE-api: model size in memory right after the refresh: 705.4 MB
```
