# Harness run 20261120T232147Z-v30-330a

- Task: refresh
- Variant: v30-double-instead-of-fixed
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 546ca44d-f8f9-436c-add9-99d99c19638b
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,784 MB, Power Query 1,318 MB, duration 8 min, CPU 909 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 57f07e8d-e6a1-4e5f-81c6-a03557fec18a, 2026-11-20T23:22:59.313 to 2026-11-20T23:31:20.23, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v30-double-instead-of-fixed on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 1,784 MB vs 1,841 MB (-57 MB), Power Query 1,318 MB vs 1,707 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (59%); F16 5,054 MB: fits (35%); F32 10,174 MB: fits (18%); F64 25,534 MB: fits (7%); PPU 102,334 MB: fits (2%); F2-csv 3,000 MB: fits (59%); F2-sql 3,000 MB: fits (59%); F64-NE 25,534 MB: fits (7%); F64-NE-csv 25,534 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  82a0b18f-7fcc-4d91-84c8-ad3d394d13f0 TabularSequencePoint        481.1     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        474.1   184.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        468.0   184.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        465.0   184.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        144.4   156.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        142.8   142.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         43.0    24.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         40.1    24.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         35.8    23.9  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.6    17.2        0
                                         Customer.Name       TabularRefresh          6.5     0.0        0
                                    Sales.Order Number       TabularRefresh          6.4     0.0        0
```

## Log

```
2026-11-20T23:22:28Z run 20261120T232147Z-v30-330a: variant=v30-double-instead-of-fixed data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T23:22:40Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T23:22:43Z F64: v30-double-instead-of-fixed is 82a0b18f-7fcc-4d91-84c8-ad3d394d13f0, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:22:59Z F64: model size in memory before the refresh: 66.4 MB
2026-11-20T23:22:59Z F64: refresh started, request 57f07e8d-e6a1-4e5f-81c6-a03557fec18a
2026-11-20T23:31:40Z F64: refresh refreshed (Completed) 
2026-11-20T23:31:41Z F64: monitoring database Monitoring KQL database
2026-11-20T23:33:17Z F64: ExecutionMetrics event found
2026-11-20T23:33:20Z F64: model size in memory right after the refresh: 700.7 MB
```
