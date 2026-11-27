# Harness run 20261122T024257Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: bf69c715-a91b-4f8d-b059-1546c403923b
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,085 MB, Power Query 201 MB, duration 16 min, CPU 1,379 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 65e5e246-0fa9-4656-b2e1-e94c99ca022a, 2026-11-22T02:45:44.503 to 2026-11-22T03:02:30.167, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-10m-v1: refreshed, peak 1,090 MB (2026-11-21T22:48:17Z).
  - Peak change: -5 MB (-0.5%).
- Model size in memory when the full refresh started: 705 MB. The refresh may use the SKU maximum minus this: 24,895 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,361 MB: fits (46%); F16 4,415 MB: fits (25%); F32 9,535 MB: fits (11%); F64 24,895 MB: fits (4%); PPU 101,695 MB: fits (1%); F2-csv 2,361 MB: fits (46%); F2-sql 2,361 MB: fits (46%); F64-NE 24,895 MB: fits (4%); F64-NE-csv 24,895 MB: fits (4%); F64-NE-api 24,895 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        989.1     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        983.1   150.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        979.7   150.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        977.0   150.0 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        125.7   137.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        124.3   124.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         55.6    19.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.8    19.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         48.4    19.3  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.1    15.7        0
                                    Sales.Order Number       TabularRefresh          5.5     0.0        0
                                         Customer.Name       TabularRefresh          5.3     0.0        0
```

## Log

```
2026-11-22T02:43:34Z run 20261122T024257Z-v00-c057: variant=v00-baseline data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T02:43:37Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T02:43:56Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (12 files)
2026-11-22T02:45:27Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T02:45:27Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T02:45:44Z F64-NE-api: model size in memory before the refresh: 705.2 MB
2026-11-22T02:45:44Z F64-NE-api: refresh started, request 65e5e246-0fa9-4656-b2e1-e94c99ca022a
2026-11-22T03:02:57Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T03:02:57Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T03:03:47Z F64-NE-api: ExecutionMetrics event found
2026-11-22T03:04:05Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
