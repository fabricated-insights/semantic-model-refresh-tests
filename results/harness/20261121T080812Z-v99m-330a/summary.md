# Harness run 20261121T080812Z-v99m-330a

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 9352c55a-4800-4460-b955-675cd53ff87b
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,718 MB, Power Query 1,197 MB, duration 11 min, CPU 1,239 s, rows 215,496,424, model 1,033 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 5c4c5e9d-63d8-4436-bebd-97417d290e7e, 2026-11-21T08:09:10.527 to 2026-11-21T08:20:33.84, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64 data-10m-v1: refreshed, peak 2,532 MB (2026-11-21T01:24:06Z).
  - Peak change: -814 MB (-32.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 1,718 MB vs 1,842 MB (-124 MB), Power Query 1,197 MB vs 1,706 MB, model 1,033 MB vs 700 MB.
- Model size in memory when the full refresh started: 1,033 MB. The refresh may use the SKU maximum minus this: 24,567 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,033 MB: fits (85%); F16 4,087 MB: fits (42%); F32 9,207 MB: fits (19%); F64 24,567 MB: fits (7%); PPU 101,367 MB: fits (2%); F2-csv 2,033 MB: fits (85%); F2-sql 2,033 MB: fits (85%); F64-NE 24,567 MB: fits (7%); F64-NE-csv 24,567 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  653e733e-f558-46e8-a7e4-42a4c2c8fddd TabularSequencePoint        658.2     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        581.6   212.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        573.7   212.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        570.8   212.2 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        115.7   136.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        113.2   113.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         54.6    31.3        0
                                Sales.Sales Line Label       TabularRefresh         53.1    52.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         50.9    31.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         46.2    30.7  1679846
                                   Sales.Customer Name       TabularRefresh         41.2    35.9        0
                         Sales.Customer Lifetime Sales       TabularRefresh         21.7    16.4        0
```

## Log

```
2026-11-21T08:08:37Z run 20261121T080812Z-v99m-330a: variant=v99m-baseline-pq data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T08:08:51Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T08:08:53Z F64: v99m-baseline-pq is 653e733e-f558-46e8-a7e4-42a4c2c8fddd, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T08:09:10Z F64: model size in memory before the refresh: 1033.2 MB
2026-11-21T08:09:10Z F64: refresh started, request 5c4c5e9d-63d8-4436-bebd-97417d290e7e
2026-11-21T08:20:52Z F64: refresh refreshed (Completed) 
2026-11-21T08:20:52Z F64: monitoring database Monitoring KQL database
2026-11-21T08:22:28Z F64: ExecutionMetrics event found
2026-11-21T08:24:38Z F64: model size in memory right after the refresh: 1033.2 MB
```
