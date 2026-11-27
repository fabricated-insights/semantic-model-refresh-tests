# Harness run 20261121T123429Z-v29-330a

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 3d61a776-65f7-4962-b024-8c7b0982d597
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,609 MB, Power Query 1,939 MB, duration 9 min, CPU 1,082 s, rows 25,506,840, model 656 MB (Backup step in SemanticModelLogs)
- Refresh request a75966b1-5a47-46b4-98b9-beda6df4be82, 2026-11-21T12:37:58.73 to 2026-11-21T12:47:20.337, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v29-keys-as-text on F64 data-10m-v1: refreshed, peak 2,267 MB (2026-11-21T06:19:05Z).
  - Peak change: +342 MB (+15.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 2,609 MB vs 1,649 MB (+960 MB), Power Query 1,939 MB vs 1,417 MB, model 656 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,148 MB. The refresh may use the SKU maximum minus this: 24,452 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,918 MB: OVER (136%); F16 3,972 MB: fits (66%); F32 9,092 MB: fits (29%); F64 24,452 MB: fits (11%); PPU 101,252 MB: fits (3%); F2-csv 1,918 MB: OVER (136%); F2-sql 1,918 MB: OVER (136%); F64-NE 24,452 MB: fits (11%); F64-NE-csv 24,452 MB: fits (11%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8a2beb05-98b9-4e44-92de-799777abce23 TabularSequencePoint        544.5     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        506.9   267.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        501.1   267.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        497.7   267.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        143.9   143.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         44.4    28.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.2    28.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.4    28.5  1679846
                                    Sales.Order Number       TabularRefresh         35.9     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.4    17.8        0
                                         Customer.Name       TabularRefresh          7.1     0.0        0
                                     Sales.CustomerKey       TabularRefresh          6.5     0.0        0
```

## Log

```
2026-11-21T12:37:15Z run 20261121T123429Z-v29-330a: variant=v29-keys-as-text data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T12:37:29Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T12:37:31Z F64: v29-keys-as-text is 8a2beb05-98b9-4e44-92de-799777abce23, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T12:37:58Z F64: model size in memory before the refresh: 1147.6 MB
2026-11-21T12:37:58Z F64: refresh started, request a75966b1-5a47-46b4-98b9-beda6df4be82
2026-11-21T12:47:40Z F64: refresh refreshed (Completed) 
2026-11-21T12:47:40Z F64: monitoring database Monitoring KQL database
2026-11-21T12:48:29Z F64: ExecutionMetrics event found
2026-11-21T12:49:04Z F64: model size in memory right after the refresh: 1147.6 MB
```
