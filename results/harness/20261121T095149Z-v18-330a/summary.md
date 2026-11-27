# Harness run 20261121T095149Z-v18-330a

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a226ce18-31a1-43ce-a6b8-d15661ed0776
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,089 MB, Power Query 2,954 MB, duration 9 min, CPU 1,051 s, rows 25,507,430, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 28e127b5-eb6b-4402-9321-513efc34564d, 2026-11-21T09:52:57.543 to 2026-11-21T10:02:33.957, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64 data-10m-v1: refreshed, peak 2,946 MB (2026-11-21T03:11:04Z).
  - Peak change: +143 MB (+4.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 3,089 MB vs 1,649 MB (+1,440 MB), Power Query 2,954 MB vs 1,417 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: OVER (131%); F16 4,420 MB: fits (70%); F32 9,540 MB: fits (32%); F64 24,900 MB: fits (12%); PPU 101,700 MB: fits (3%); F2-csv 2,366 MB: OVER (131%); F2-sql 2,366 MB: OVER (131%); F64-NE 24,900 MB: fits (12%); F64-NE-csv 24,900 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  488c2f22-ab75-4ac9-87fa-79b129d25c49 TabularSequencePoint        556.5     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        548.9   188.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        540.2   188.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        538.0   188.3 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        114.0   125.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        112.2   112.1        0
                 Store Year Summary.Store Year Summary       TabularRefresh         83.2     0.0        0
                 Store Year Summary.Store Year Summary           ExecuteSql         83.1     0.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.4    26.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.1    26.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.8    25.7  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.6     0.0        0
```

## Log

```
2026-11-21T09:52:27Z run 20261121T095149Z-v18-330a: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T09:52:38Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T09:52:40Z F64: v18-pq-10m-summary is 488c2f22-ab75-4ac9-87fa-79b129d25c49, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T09:52:57Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T09:52:57Z F64: refresh started, request 28e127b5-eb6b-4402-9321-513efc34564d
2026-11-21T10:02:39Z F64: refresh refreshed (Completed) 
2026-11-21T10:02:40Z F64: monitoring database Monitoring KQL database
2026-11-21T10:04:15Z F64: ExecutionMetrics event found
2026-11-21T10:04:18Z F64: model size in memory right after the refresh: 700.0 MB
```
