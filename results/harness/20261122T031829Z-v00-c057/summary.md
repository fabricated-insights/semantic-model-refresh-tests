# Harness run 20261122T031829Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 01265580-a0b8-4c6a-8038-938e10f70a8e
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,092 MB, Power Query 992 MB, duration 9 min, CPU 893 s, rows 25,506,840, model 783 MB (Backup step in SemanticModelLogs)
- Refresh request 1321b0a2-47b8-47d6-aed8-c634ff0be8e8, 2026-11-22T03:23:35.243 to 2026-11-22T03:33:07.723, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-10m-v1: refreshed, peak 1,842 MB (2026-11-22T03:17:56Z).
  - Peak change: -750 MB (-40.7%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (46%); F16 4,420 MB: fits (25%); F32 9,540 MB: fits (11%); F64 24,900 MB: fits (4%); PPU 101,700 MB: fits (1%); F2-csv 2,366 MB: fits (46%); F2-sql 2,366 MB: fits (46%); F64-NE 24,900 MB: fits (4%); F64-NE-csv 24,900 MB: fits (4%); F64-NE-api 24,900 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec     Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        557.4     0.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        551.3   145.6        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        546.9   145.5        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        544.4   145.5 23719935
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        113.4   123.9        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        112.1   111.9        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         47.3    19.3        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.5    19.3        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.9    18.9  1679846
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh         10.6     0.5        0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh         10.2     0.1        0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh         10.2     0.1        0
```

## Log

```
2026-11-22T03:20:44Z run 20261122T031829Z-v00-c057: variant=v00-baseline data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T03:20:46Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T03:21:21Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (12 files)
2026-11-22T03:22:52Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType sql
2026-11-22T03:22:52Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-22T03:23:35Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-22T03:23:35Z F64-NE-api: refresh started, request 1321b0a2-47b8-47d6-aed8-c634ff0be8e8
2026-11-22T03:33:16Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T03:33:17Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T03:34:52Z F64-NE-api: ExecutionMetrics event found
2026-11-22T03:34:55Z F64-NE-api: model size in memory right after the refresh: 705.3 MB
```
