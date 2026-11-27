# Harness run 20261121T133658Z-v33-330a

- Task: refresh
- Variant: v33-auto-date-time
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 2412ee9f-5fd0-44a7-be9c-92513bb3b271
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,708 MB, Power Query 1,163 MB, duration 6 min, CPU 577 s, rows 25,736,944, model 779 MB (Backup step in SemanticModelLogs)
- Refresh request 018062f2-63fc-41a0-b500-4a06abc3b62c, 2026-11-21T13:39:50.813 to 2026-11-21T13:46:01.407, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v33-auto-date-time on F64 data-10m-v1: refreshed, peak 1,951 MB (2026-11-21T07:14:37Z).
  - Peak change: -243 MB (-12.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 1,708 MB vs 1,649 MB (+59 MB), Power Query 1,163 MB vs 1,417 MB, model 779 MB vs 778 MB.
- Model size in memory when the full refresh started: 703 MB. The refresh may use the SKU maximum minus this: 24,897 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,363 MB: fits (72%); F16 4,417 MB: fits (39%); F32 9,537 MB: fits (18%); F64 24,897 MB: fits (7%); PPU 101,697 MB: fits (2%); F2-csv 2,363 MB: fits (72%); F2-sql 2,363 MB: fits (72%); F64-NE 24,897 MB: fits (7%); F64-NE-csv 24,897 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  79c2f30d-ee15-45f7-92a8-73654d03e1a1 TabularSequencePoint        356.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        352.2   109.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        349.3   109.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        348.3   109.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         55.8    64.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         54.8    54.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         24.7    13.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         23.7    13.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         21.8    12.7  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          5.6    11.2        0
                                         Customer.Name       TabularRefresh          3.8     0.0        0
                                    Sales.Order Number       TabularRefresh          3.7     0.0        0
```

## Log

```
2026-11-21T13:39:13Z run 20261121T133658Z-v33-330a: variant=v33-auto-date-time data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T13:39:25Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T13:39:27Z F64: v33-auto-date-time is 79c2f30d-ee15-45f7-92a8-73654d03e1a1, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T13:39:50Z F64: model size in memory before the refresh: 702.7 MB
2026-11-21T13:39:50Z F64: refresh started, request 018062f2-63fc-41a0-b500-4a06abc3b62c
2026-11-21T13:46:02Z F64: refresh refreshed (Completed) 
2026-11-21T13:46:02Z F64: monitoring database Monitoring KQL database
2026-11-21T13:48:38Z F64: ExecutionMetrics event found
2026-11-21T13:48:40Z F64: model size in memory right after the refresh: 702.7 MB
```
