# Harness run 20261121T115246Z-v26-330a

- Task: refresh
- Variant: v26-bad-dax
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 64d2c9cc-6b8f-4e32-8afc-73ae126d7f3b
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,650 MB, Power Query 1,193 MB, duration 10 min, CPU 1,073 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 75315b75-fea0-46d0-b625-102364868e6e, 2026-11-21T11:54:00.003 to 2026-11-21T12:04:25.25, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v26-bad-dax on F64 data-10m-v1: refreshed, peak 2,296 MB (2026-11-21T05:33:41Z).
  - Peak change: -646 MB (-28.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 1,650 MB vs 1,649 MB (+1 MB), Power Query 1,193 MB vs 1,417 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: fits (70%); F16 4,420 MB: fits (37%); F32 9,540 MB: fits (17%); F64 24,900 MB: fits (7%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: fits (70%); F2-sql 2,366 MB: fits (70%); F64-NE 24,900 MB: fits (7%); F64-NE-csv 24,900 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  59ff6c07-aebe-46b6-b8b5-9ad2216819f2 TabularSequencePoint        605.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        597.5   216.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        589.4   216.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        586.3   216.3 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        144.7   156.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        142.8   142.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         50.0    28.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.7    28.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         41.2    27.4  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.5    18.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.0     0.0        0
                                         Customer.Name       TabularRefresh          7.2     0.0        0
```

## Log

```
2026-11-21T11:53:31Z run 20261121T115246Z-v26-330a: variant=v26-bad-dax data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T11:53:40Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T11:53:42Z F64: v26-bad-dax is 59ff6c07-aebe-46b6-b8b5-9ad2216819f2, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T11:53:59Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T11:54:00Z F64: refresh started, request 75315b75-fea0-46d0-b625-102364868e6e
2026-11-21T12:04:42Z F64: refresh refreshed (Completed) 
2026-11-21T12:04:42Z F64: monitoring database Monitoring KQL database
2026-11-21T12:06:17Z F64: ExecutionMetrics event found
2026-11-21T12:06:21Z F64: model size in memory right after the refresh: 700.0 MB
```
