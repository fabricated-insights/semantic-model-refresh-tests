# Harness run 20261121T221617Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: f0ba11bd-e1c2-448e-888e-652a7ecb9475
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,714 MB, Power Query 1,596 MB, duration 8 min, CPU 818 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 9764d980-43d4-4784-b343-f55b50655653, 2026-11-21T22:20:56.883 to 2026-11-21T22:28:49.483, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64-NE-api data-10m-v1: refreshed, peak 1,085 MB (2026-11-21T22:16:00Z).
  - Peak change: +629 MB (+58.0%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (72%); F16 4,420 MB: fits (39%); F32 9,540 MB: fits (18%); F64 24,900 MB: fits (7%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (72%); F2-sql 2,366 MB: fits (72%); F64-NE 24,900 MB: fits (7%); F64-NE-csv 24,900 MB: fits (7%); F64-NE-api 24,900 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  39e2573f-bd29-438e-8f69-4eb7fb159b32 TabularSequencePoint        455.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        449.3   148.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        442.3   148.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        439.4   148.7 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        125.3   135.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        123.9   123.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         38.4    19.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         33.6    19.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         30.1    19.2  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          7.6    14.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          6.6     0.0        0
                                         Customer.Name       TabularRefresh          5.3     0.0        0
```

## Log

```
2026-11-21T22:18:24Z run 20261121T221617Z-v00-c057: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T22:18:26Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T22:19:01Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (12 files)
2026-11-21T22:20:32Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T22:20:32Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T22:20:56Z F64-NE-api: model size in memory before the refresh: 700.0 MB
2026-11-21T22:20:56Z F64-NE-api: refresh started, request 9764d980-43d4-4784-b343-f55b50655653
2026-11-21T22:29:08Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T22:29:08Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T22:30:43Z F64-NE-api: ExecutionMetrics event found
2026-11-21T22:31:02Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
