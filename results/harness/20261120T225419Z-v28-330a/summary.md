# Harness run 20261120T225419Z-v28-330a

- Task: refresh
- Variant: v28-types-all-text
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a2253ffa-5cee-490b-96ca-e1d7ba0bd432
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,922 MB, Power Query 1,708 MB, duration 9 min, CPU 1,087 s, rows 25,506,840, model 657 MB (Backup step in SemanticModelLogs)
- Refresh request 7d5196fa-57e9-4df1-b54b-9a4d3f13d6ee, 2026-11-20T22:55:19.503 to 2026-11-20T23:04:26.22, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v28-types-all-text on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 1,922 MB vs 1,841 MB (+81 MB), Power Query 1,708 MB vs 1,707 MB, model 657 MB vs 778 MB.
- Model size in memory when the full refresh started: 96 MB. The refresh may use the SKU maximum minus this: 25,504 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,970 MB: fits (65%); F16 5,024 MB: fits (38%); F32 10,144 MB: fits (19%); F64 25,504 MB: fits (8%); PPU 102,304 MB: fits (2%); F2-csv 2,970 MB: fits (65%); F2-sql 2,970 MB: fits (65%); F64-NE 25,504 MB: fits (8%); F64-NE-csv 25,504 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  bc793114-53e1-4476-8e50-c4b0c5b15603 TabularSequencePoint        530.0     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        495.0   304.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        487.6   304.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        486.0   304.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        112.8   112.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         44.3    30.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         40.3    30.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         37.4    29.9  1679846
                                    Sales.Order Number       TabularRefresh         33.3     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.8    17.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          7.2     0.0        0
                                         Customer.Name       TabularRefresh          6.5     0.0        0
```

## Log

```
2026-11-20T22:54:52Z run 20261120T225419Z-v28-330a: variant=v28-types-all-text data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T22:55:00Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T22:55:04Z F64: v28-types-all-text is bc793114-53e1-4476-8e50-c4b0c5b15603, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:55:19Z F64: model size in memory before the refresh: 95.8 MB
2026-11-20T22:55:19Z F64: refresh started, request 7d5196fa-57e9-4df1-b54b-9a4d3f13d6ee
2026-11-20T23:04:36Z F64: refresh refreshed (Completed) 
2026-11-20T23:04:37Z F64: monitoring database Monitoring KQL database
2026-11-20T23:06:13Z F64: ExecutionMetrics event found
2026-11-20T23:06:16Z F64: model size in memory right after the refresh: 1176.2 MB
```
