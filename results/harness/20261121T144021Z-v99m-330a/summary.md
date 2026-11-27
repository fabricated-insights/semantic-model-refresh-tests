# Harness run 20261121T144021Z-v99m-330a

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: dc6f9998-9d4a-4b43-9bce-fa10518beca5
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,717 MB, Power Query 1,408 MB, duration 11 min, CPU 1,203 s, rows 215,496,424, model 1,033 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request bb37850b-94ee-47a1-8f36-9a5f28bc4f37, 2026-11-21T14:43:47.203 to 2026-11-21T14:54:57.2, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64 data-10m-v1: refreshed, peak 1,718 MB (2026-11-21T08:24:36Z).
  - Peak change: -1 MB (-0.1%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 1,717 MB vs 1,649 MB (+68 MB), Power Query 1,408 MB vs 1,417 MB, model 1,033 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,033 MB. The refresh may use the SKU maximum minus this: 24,567 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,033 MB: fits (84%); F16 4,087 MB: fits (42%); F32 9,207 MB: fits (19%); F64 24,567 MB: fits (7%); PPU 101,367 MB: fits (2%); F2-csv 2,033 MB: fits (84%); F2-sql 2,033 MB: fits (84%); F64-NE 24,567 MB: fits (7%); F64-NE-csv 24,567 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  653e733e-f558-46e8-a7e4-42a4c2c8fddd TabularSequencePoint        645.9     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        568.7   204.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        561.1   204.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        558.4   204.3 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        113.3   133.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        110.8   110.6        0
                                Sales.Sales Line Label       TabularRefresh         53.2    52.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.7    27.1        0
                                   Sales.Customer Name       TabularRefresh         42.3    36.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.1    27.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         37.8    26.5  1679846
                         Sales.Customer Lifetime Sales       TabularRefresh         21.9    16.6        0
```

## Log

```
2026-11-21T14:43:05Z run 20261121T144021Z-v99m-330a: variant=v99m-baseline-pq data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T14:43:18Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T14:43:20Z F64: v99m-baseline-pq is 653e733e-f558-46e8-a7e4-42a4c2c8fddd, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T14:43:47Z F64: model size in memory before the refresh: 1033.2 MB
2026-11-21T14:43:47Z F64: refresh started, request bb37850b-94ee-47a1-8f36-9a5f28bc4f37
2026-11-21T14:54:59Z F64: refresh refreshed (Completed) 
2026-11-21T14:54:59Z F64: monitoring database Monitoring KQL database
2026-11-21T14:56:35Z F64: ExecutionMetrics event found
2026-11-21T14:58:45Z F64: model size in memory right after the refresh: 1033.2 MB
```
