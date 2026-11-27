# Harness run 20261121T000838Z-v33-330a

- Task: refresh
- Variant: v33-auto-date-time
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 5a22d833-3ca5-46d5-b1d5-d6f33300e121
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,998 MB, Power Query 1,408 MB, duration 6 min, CPU 577 s, rows 25,736,944, model 779 MB (Backup step in SemanticModelLogs)
- Refresh request 399decd1-d382-43a3-903a-5c7bcdeb7efe, 2026-11-21T00:11:32.567 to 2026-11-21T00:17:46.1, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v33-auto-date-time on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 1,998 MB vs 1,841 MB (+157 MB), Power Query 1,408 MB vs 1,707 MB, model 779 MB vs 778 MB.
- Model size in memory when the full refresh started: 70 MB. The refresh may use the SKU maximum minus this: 25,530 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,996 MB: fits (67%); F16 5,050 MB: fits (40%); F32 10,170 MB: fits (20%); F64 25,530 MB: fits (8%); PPU 102,330 MB: fits (2%); F2-csv 2,996 MB: fits (67%); F2-sql 2,996 MB: fits (67%); F64-NE 25,530 MB: fits (8%); F64-NE-csv 25,530 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec      Rows
                  79c2f30d-ee15-45f7-92a8-73654d03e1a1 TabularSequencePoint        359.8     0.1         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        355.9   108.6         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        352.3   108.6         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        351.4   108.6  23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         53.6    62.3         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         52.5    52.5         0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         25.3    13.2         0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         23.9    13.2         0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         22.1    12.9   1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          5.5    10.8         0
                                         Customer.Name       TabularRefresh          4.0     0.0         0
                  79c2f30d-ee15-45f7-92a8-73654d03e1a1               Backup          3.6     0.2 817083412
```

## Log

```
2026-11-21T00:10:52Z run 20261121T000838Z-v33-330a: variant=v33-auto-date-time data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T00:11:04Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T00:11:08Z F64: v33-auto-date-time is 79c2f30d-ee15-45f7-92a8-73654d03e1a1, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:11:32Z F64: model size in memory before the refresh: 69.7 MB
2026-11-21T00:11:32Z F64: refresh started, request 399decd1-d382-43a3-903a-5c7bcdeb7efe
2026-11-21T00:18:13Z F64: refresh refreshed (Completed) 
2026-11-21T00:18:14Z F64: monitoring database Monitoring KQL database
2026-11-21T00:19:03Z F64: ExecutionMetrics event found
2026-11-21T00:19:22Z F64: model size in memory right after the refresh: 702.7 MB
```
