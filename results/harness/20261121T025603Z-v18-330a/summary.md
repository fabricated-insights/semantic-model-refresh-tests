# Harness run 20261121T025603Z-v18-330a

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a58eff16-4783-413b-a0a4-f2a5cf1186af
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,946 MB, Power Query 2,812 MB, duration 10 min, CPU 1,155 s, rows 25,507,430, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request e4fbc07c-8867-4ea9-911f-686d71c89b3b, 2026-11-21T02:57:13.49 to 2026-11-21T03:07:55.64, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64 data-10m-v1: refreshed, peak 3,290 MB (2026-11-20T20:24:11Z).
  - Peak change: -344 MB (-10.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,946 MB vs 1,842 MB (+1,104 MB), Power Query 2,812 MB vs 1,706 MB, model 778 MB vs 700 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: OVER (125%); F16 4,420 MB: fits (67%); F32 9,540 MB: fits (31%); F64 24,900 MB: fits (12%); PPU 101,700 MB: fits (3%); F2-csv 2,366 MB: OVER (125%); F2-sql 2,366 MB: OVER (125%); F64-NE 24,900 MB: fits (12%); F64-NE-csv 24,900 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  488c2f22-ab75-4ac9-87fa-79b129d25c49 TabularSequencePoint        619.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        610.9   197.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        602.4   197.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        598.5   197.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        137.6   149.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        135.6   135.3        0
                 Store Year Summary.Store Year Summary       TabularRefresh         89.2     0.0        0
                 Store Year Summary.Store Year Summary           ExecuteSql         89.1     0.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         51.2    26.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         46.9    26.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         43.2    26.2  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.0    17.9        0
```

## Log

```
2026-11-21T02:56:37Z run 20261121T025603Z-v18-330a: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T02:56:49Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T02:56:51Z F64: v18-pq-10m-summary is 488c2f22-ab75-4ac9-87fa-79b129d25c49, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T02:57:13Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T02:57:13Z F64: refresh started, request e4fbc07c-8867-4ea9-911f-686d71c89b3b
2026-11-21T03:08:25Z F64: refresh refreshed (Completed) 
2026-11-21T03:08:25Z F64: monitoring database Monitoring KQL database
2026-11-21T03:11:02Z F64: ExecutionMetrics event found
2026-11-21T03:11:05Z F64: model size in memory right after the refresh: 700.0 MB
```
