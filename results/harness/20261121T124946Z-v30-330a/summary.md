# Harness run 20261121T124946Z-v30-330a

- Task: refresh
- Variant: v30-double-instead-of-fixed
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b6fac224-2113-4205-9e99-5de6b5c9b7ff
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,652 MB, Power Query 1,409 MB, duration 8 min, CPU 900 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 347a8b30-c22d-4a11-80e1-e39e515f8b60, 2026-11-21T12:52:48.753 to 2026-11-21T13:01:02.57, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v30-double-instead-of-fixed on F64 data-10m-v1: refreshed, peak 1,792 MB (2026-11-21T06:31:18Z).
  - Peak change: -140 MB (-7.8%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 1,652 MB vs 1,649 MB (+3 MB), Power Query 1,409 MB vs 1,417 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 701 MB. The refresh may use the SKU maximum minus this: 24,899 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,365 MB: fits (70%); F16 4,419 MB: fits (37%); F32 9,539 MB: fits (17%); F64 24,899 MB: fits (7%); PPU 101,699 MB: fits (2%); F2-csv 2,365 MB: fits (70%); F2-sql 2,365 MB: fits (70%); F64-NE 24,899 MB: fits (7%); F64-NE-csv 24,899 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  82a0b18f-7fcc-4d91-84c8-ad3d394d13f0 TabularSequencePoint        474.1     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        466.9   185.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        459.9   185.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        456.4   185.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        144.3   156.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        142.6   142.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         42.5    24.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         39.3    24.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         35.2    23.7  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.9    17.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          6.8     0.0        0
                                    Sales.Order Number       TabularRefresh          6.6     0.0        0
```

## Log

```
2026-11-21T12:52:09Z run 20261121T124946Z-v30-330a: variant=v30-double-instead-of-fixed data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T12:52:21Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T12:52:23Z F64: v30-double-instead-of-fixed is 82a0b18f-7fcc-4d91-84c8-ad3d394d13f0, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T12:52:48Z F64: model size in memory before the refresh: 700.7 MB
2026-11-21T12:52:49Z F64: refresh started, request 347a8b30-c22d-4a11-80e1-e39e515f8b60
2026-11-21T13:01:30Z F64: refresh refreshed (Completed) 
2026-11-21T13:01:30Z F64: monitoring database Monitoring KQL database
2026-11-21T13:04:07Z F64: ExecutionMetrics event found
2026-11-21T13:04:10Z F64: model size in memory right after the refresh: 700.7 MB
```
