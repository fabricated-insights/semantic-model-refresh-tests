# Harness run 20261121T223133Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 15a487db-605a-49f7-90df-52fb80b55b49
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,090 MB, Power Query 573 MB, duration 10 min, CPU 913 s, rows 25,506,840, model 783 MB (Backup step in SemanticModelLogs)
- Refresh request 2b5a0ca8-eb95-4e94-980a-623ab36cffc2, 2026-11-21T22:36:28.663 to 2026-11-21T22:46:16.597, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-10m-v1: refreshed, peak 1,714 MB (2026-11-21T22:31:00Z).
  - Peak change: -624 MB (-36.4%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (46%); F16 4,420 MB: fits (25%); F32 9,540 MB: fits (11%); F64 24,900 MB: fits (4%); PPU 101,700 MB: fits (1%); F2-csv 2,366 MB: fits (46%); F2-sql 2,366 MB: fits (46%); F64-NE 24,900 MB: fits (4%); F64-NE-csv 24,900 MB: fits (4%); F64-NE-api 24,900 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec     Rows
                                    39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        570.0     0.0        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        564.0   148.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        557.2   148.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        554.6   148.1 23719935
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        116.6   127.3        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        115.3   115.2        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         47.8    19.2        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         41.0    19.2        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         37.6    18.8  1679846
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh         12.3     0.4        0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh         12.0     0.1        0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh         12.0     0.1        0
```

## Log

```
2026-11-21T22:33:57Z run 20261121T223133Z-v00-c057: variant=v00-baseline data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T22:34:00Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T22:34:34Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (12 files)
2026-11-21T22:36:06Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T22:36:06Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T22:36:28Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-21T22:36:28Z F64-NE-api: refresh started, request 2b5a0ca8-eb95-4e94-980a-623ab36cffc2
2026-11-21T22:46:40Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T22:46:40Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T22:48:15Z F64-NE-api: ExecutionMetrics event found
2026-11-21T22:48:18Z F64-NE-api: model size in memory right after the refresh: 705.2 MB
```
