# Harness run 20261120T224305Z-v27-330a

- Task: refresh
- Variant: v27-high-cardinality-visuals
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: f157c74f-566d-46f3-bde3-4ce0f36b28e2
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,781 MB, Power Query 1,193 MB, duration 6 min, CPU 551 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request edb81a4c-0f6a-47a1-8a44-a86a9d6b025e, 2026-11-20T22:45:58.62 to 2026-11-20T22:51:56.107, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v27-high-cardinality-visuals on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 1,781 MB vs 1,841 MB (-60 MB), Power Query 1,193 MB vs 1,707 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (59%); F16 5,054 MB: fits (35%); F32 10,174 MB: fits (18%); F64 25,534 MB: fits (7%); PPU 102,334 MB: fits (2%); F2-csv 3,000 MB: fits (59%); F2-sql 3,000 MB: fits (59%); F64-NE 25,534 MB: fits (7%); F64-NE-csv 25,534 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec      Rows
                  65980d29-ea56-4b4c-9a03-d5c7d50cb6db TabularSequencePoint        343.4     0.0         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        339.4   102.8         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        336.4   102.8         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        335.5   102.8  23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         51.3    60.0         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         50.2    50.2         0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         24.3    12.9         0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         22.7    12.9         0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         20.8    12.6   1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          5.4    10.4         0
                                         Customer.Name       TabularRefresh          3.8     0.0         0
                  65980d29-ea56-4b4c-9a03-d5c7d50cb6db               Backup          3.6     0.2 815653357
```

## Log

```
2026-11-20T22:45:20Z run 20261120T224305Z-v27-330a: variant=v27-high-cardinality-visuals data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T22:45:34Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T22:45:37Z F64: v27-high-cardinality-visuals is 65980d29-ea56-4b4c-9a03-d5c7d50cb6db, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:45:58Z F64: model size in memory before the refresh: 66.2 MB
2026-11-20T22:45:58Z F64: refresh started, request edb81a4c-0f6a-47a1-8a44-a86a9d6b025e
2026-11-20T22:52:10Z F64: refresh refreshed (Completed) 
2026-11-20T22:52:10Z F64: monitoring database Monitoring KQL database
2026-11-20T22:53:49Z F64: ExecutionMetrics event found
2026-11-20T22:53:51Z F64: model size in memory right after the refresh: 700.0 MB
```
