# Harness run 20261122T005141Z-v18-c057

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 2fa26f36-6e20-403e-ac14-c4d5f8de38c6
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,095 MB, Power Query 901 MB, duration 11 min, CPU 1,089 s, rows 25,507,430, model 788 MB (Backup step in SemanticModelLogs)
- Refresh request a6a75220-8443-402c-9c6f-4f533e367e74, 2026-11-22T00:55:05.197 to 2026-11-22T01:06:37.403, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64-NE-api data-10m-v1: refreshed, peak 3,487 MB (2026-11-22T00:51:13Z).
  - Peak change: -2,392 MB (-68.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T22:48:17Z): peak 1,095 MB vs 1,090 MB (+5 MB), Power Query 901 MB vs 573 MB, model 788 MB vs 783 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (46%); F16 4,420 MB: fits (25%); F32 9,540 MB: fits (11%); F64 24,900 MB: fits (4%); PPU 101,700 MB: fits (1%); F2-csv 2,366 MB: fits (46%); F2-sql 2,366 MB: fits (46%); F64-NE 24,900 MB: fits (4%); F64-NE-csv 24,900 MB: fits (4%); F64-NE-api 24,900 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec     Rows
                                    37127252-994e-449c-81a8-0167affba946 TabularSequencePoint        671.0     0.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        663.9   181.2        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        655.5   181.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        652.8   181.1 23719935
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        134.5   147.6        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        132.9   132.7        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         58.3    23.7        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         49.8    23.6        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         46.0    23.2  1679846
                                   Store Year Summary.Store Year Summary       TabularRefresh         15.6     0.0        0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh         12.4     0.6        0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh         12.0     0.1        0
```

## Log

```
2026-11-22T00:52:27Z run 20261122T005141Z-v18-c057: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T00:52:31Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T00:53:05Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (13 files)
2026-11-22T00:54:36Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType sql
2026-11-22T00:54:37Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-22T00:55:05Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-22T00:55:05Z F64-NE-api: refresh started, request a6a75220-8443-402c-9c6f-4f533e367e74
2026-11-22T01:06:47Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T01:06:47Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T01:08:22Z F64-NE-api: ExecutionMetrics event found
2026-11-22T01:08:25Z F64-NE-api: model size in memory right after the refresh: 709.9 MB
```
