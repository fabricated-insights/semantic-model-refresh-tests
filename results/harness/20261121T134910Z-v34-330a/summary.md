# Harness run 20261121T134910Z-v34-330a

- Task: refresh
- Variant: v34-auto-date-time-no-date-table
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: e66773d1-92e0-4cd3-a88e-f78d978d4c63
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,652 MB, Power Query 1,195 MB, duration 10 min, CPU 1,056 s, rows 25,793,196, model 780 MB (Backup step in SemanticModelLogs)
- Refresh request 548a2f21-b539-4670-b6b2-c105a131224c, 2026-11-21T13:50:17.08 to 2026-11-21T14:00:30.917, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v34-auto-date-time-no-date-table on F64 data-10m-v1: refreshed, peak 3,245 MB (2026-11-21T07:33:04Z).
  - Peak change: -1,593 MB (-49.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 1,652 MB vs 1,649 MB (+3 MB), Power Query 1,195 MB vs 1,417 MB, model 780 MB vs 778 MB.
- Model size in memory when the full refresh started: 703 MB. The refresh may use the SKU maximum minus this: 24,897 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,363 MB: fits (70%); F16 4,417 MB: fits (37%); F32 9,537 MB: fits (17%); F64 24,897 MB: fits (7%); PPU 101,697 MB: fits (2%); F2-csv 2,363 MB: fits (70%); F2-sql 2,363 MB: fits (70%); F64-NE 24,897 MB: fits (7%); F64-NE-csv 24,897 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8876d3c4-cd50-45e6-b465-6758c70c6ca0 TabularSequencePoint        591.9     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        583.6   201.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        575.8   201.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        572.3   201.3 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        146.7   159.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        144.9   144.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         47.4    27.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.4    27.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.2    26.7  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.1    17.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          7.7     0.0        0
                                    Sales.Order Number       TabularRefresh          7.4     0.0        0
```

## Log

```
2026-11-21T13:49:45Z run 20261121T134910Z-v34-330a: variant=v34-auto-date-time-no-date-table data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T13:49:58Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T13:50:00Z F64: v34-auto-date-time-no-date-table is 8876d3c4-cd50-45e6-b465-6758c70c6ca0, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T13:50:17Z F64: model size in memory before the refresh: 703.3 MB
2026-11-21T13:50:17Z F64: refresh started, request 548a2f21-b539-4670-b6b2-c105a131224c
2026-11-21T14:00:59Z F64: refresh refreshed (Completed) 
2026-11-21T14:01:00Z F64: monitoring database Monitoring KQL database
2026-11-21T14:02:36Z F64: ExecutionMetrics event found
2026-11-21T14:02:38Z F64: model size in memory right after the refresh: 703.3 MB
```
