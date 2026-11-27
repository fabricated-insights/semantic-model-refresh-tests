# Harness run 20261121T050057Z-v25-330a

- Task: refresh
- Variant: v25-many-to-many
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 4124f53f-a220-40d5-8bb0-242907171411
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,224 MB, Power Query 1,725 MB, duration 6 min, CPU 781 s, rows 42,305,300, model 859 MB (Backup step in SemanticModelLogs)
- Refresh request 72e35c09-aeb9-42ff-b729-91ce73afb0e1, 2026-11-21T05:05:50.753 to 2026-11-21T05:12:31.013, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v25-many-to-many on F64 data-10m-v1: refreshed, peak 2,261 MB (2026-11-20T22:27:37Z).
  - Peak change: -37 MB (-1.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,224 MB vs 1,842 MB (+382 MB), Power Query 1,725 MB vs 1,706 MB, model 859 MB vs 700 MB.
- Model size in memory when the full refresh started: 750 MB. The refresh may use the SKU maximum minus this: 24,850 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,316 MB: fits (96%); F16 4,370 MB: fits (51%); F32 9,490 MB: fits (23%); F64 24,850 MB: fits (9%); PPU 101,650 MB: fits (2%); F2-csv 2,316 MB: fits (96%); F2-sql 2,316 MB: fits (96%); F64-NE 24,850 MB: fits (9%); F64-NE-csv 24,850 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                                  93317245-89ef-4014-abe3-f82efec8ba78 TabularSequencePoint        384.1     0.1        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        380.1   117.7        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        374.1   117.6        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        373.1   117.6 23719935
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637       TabularRefresh         91.5    49.1        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637              Process         89.5    49.0        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637             ReadData         89.2    49.0 16798460
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         60.4    69.4        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         59.1    59.0        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         36.6    21.5        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         34.6    21.4        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         31.9    21.0  1679846
```

## Log

```
2026-11-21T05:05:03Z run 20261121T050057Z-v25-330a: variant=v25-many-to-many data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T05:05:17Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T05:05:19Z F64: v25-many-to-many is 93317245-89ef-4014-abe3-f82efec8ba78, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T05:05:50Z F64: model size in memory before the refresh: 750.1 MB
2026-11-21T05:05:50Z F64: refresh started, request 72e35c09-aeb9-42ff-b729-91ce73afb0e1
2026-11-21T05:12:32Z F64: refresh refreshed (Completed) 
2026-11-21T05:12:32Z F64: monitoring database Monitoring KQL database
2026-11-21T05:14:09Z F64: ExecutionMetrics event found
2026-11-21T05:14:11Z F64: model size in memory right after the refresh: 750.1 MB
```
