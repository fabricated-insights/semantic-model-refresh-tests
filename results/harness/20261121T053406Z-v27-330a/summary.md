# Harness run 20261121T053406Z-v27-330a

- Task: refresh
- Variant: v27-high-cardinality-visuals
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 1ec365c8-de5f-451f-9001-928b5ad7553f
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,300 MB, Power Query 1,837 MB, duration 6 min, CPU 556 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 2377b951-0529-4d73-a015-fd7f77bab2ed, 2026-11-21T05:37:02.75 to 2026-11-21T05:42:56.883, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v27-high-cardinality-visuals on F64 data-10m-v1: refreshed, peak 1,781 MB (2026-11-20T22:53:50Z).
  - Peak change: +519 MB (+29.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,300 MB vs 1,842 MB (+458 MB), Power Query 1,837 MB vs 1,706 MB, model 778 MB vs 700 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (97%); F16 4,420 MB: fits (52%); F32 9,540 MB: fits (24%); F64 24,900 MB: fits (9%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (97%); F2-sql 2,366 MB: fits (97%); F64-NE 24,900 MB: fits (9%); F64-NE-csv 24,900 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  65980d29-ea56-4b4c-9a03-d5c7d50cb6db TabularSequencePoint        339.9     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        336.0   105.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        332.5   105.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        331.5   105.7 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         55.1    64.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         54.0    54.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         24.7    12.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         23.0    12.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         20.8    12.5  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          5.3    10.9        0
                                         Customer.Name       TabularRefresh          3.7     0.0        0
                                    Sales.Order Number       TabularRefresh          3.6     0.0        0
```

## Log

```
2026-11-21T05:36:24Z run 20261121T053406Z-v27-330a: variant=v27-high-cardinality-visuals data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T05:36:36Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T05:36:39Z F64: v27-high-cardinality-visuals is 65980d29-ea56-4b4c-9a03-d5c7d50cb6db, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T05:37:02Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T05:37:02Z F64: refresh started, request 2377b951-0529-4d73-a015-fd7f77bab2ed
2026-11-21T05:43:14Z F64: refresh refreshed (Completed) 
2026-11-21T05:43:14Z F64: monitoring database Monitoring KQL database
2026-11-21T05:44:49Z F64: ExecutionMetrics event found
2026-11-21T05:44:52Z F64: model size in memory right after the refresh: 700.0 MB
```
