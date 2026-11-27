# Harness run 20261122T192931Z-v00-4475

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: aefac3b5-9b75-40db-97fd-71f0745fe509
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,085 MB, Power Query 755 MB, duration 19 min, CPU 1,595 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 629b933a-dcac-4082-aa66-aa50e986aeda, 2026-11-22T19:33:54.33 to 2026-11-22T19:53:16.56, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-10m-v1: refreshed, peak 1,092 MB (2026-11-22T03:34:53Z).
  - Peak change: -7 MB (-0.6%).
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (36%); F16 5,054 MB: fits (21%); F32 10,174 MB: fits (11%); F64 25,534 MB: fits (4%); PPU 102,334 MB: fits (1%); F2-csv 3,000 MB: fits (36%); F2-sql 3,000 MB: fits (36%); F64-NE 25,534 MB: fits (4%); F64-NE-csv 25,534 MB: fits (4%); F64-NE-api 25,534 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint       1143.8     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1137.2   178.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1134.5   178.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1131.9   178.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        134.2   146.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        132.5   132.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         66.0    23.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         62.8    23.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         58.7    23.4  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.8    17.2        0
                                         Customer.Name       TabularRefresh          6.6     0.0        0
                                    Sales.Order Number       TabularRefresh          6.1     0.0        0
```

## Log

```
2026-11-22T19:31:36Z run 20261122T192931Z-v00-4475: variant=v00-baseline data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T19:31:39Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T19:31:58Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (12 files)
2026-11-22T19:33:29Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T19:33:30Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T19:33:54Z F64-NE-api: model size in memory before the refresh: 66.2 MB
2026-11-22T19:33:54Z F64-NE-api: refresh started, request 629b933a-dcac-4082-aa66-aa50e986aeda
2026-11-22T19:53:37Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T19:53:38Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T19:55:13Z F64-NE-api: ExecutionMetrics event found
2026-11-22T19:55:16Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
