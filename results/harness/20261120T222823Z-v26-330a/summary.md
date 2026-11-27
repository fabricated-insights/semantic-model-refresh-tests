# Harness run 20261120T222823Z-v26-330a

- Task: refresh
- Variant: v26-bad-dax
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 22c271bc-eee1-4152-b7b2-259c53ae9fc1
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,849 MB, Power Query 1,714 MB, duration 11 min, CPU 1,119 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request a97fa8cb-52b9-4d99-a68a-dba461462d9f, 2026-11-20T22:29:29.427 to 2026-11-20T22:40:40.06, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v26-bad-dax on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 1,849 MB vs 1,841 MB (+8 MB), Power Query 1,714 MB vs 1,707 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (62%); F16 5,054 MB: fits (37%); F32 10,174 MB: fits (18%); F64 25,534 MB: fits (7%); PPU 102,334 MB: fits (2%); F2-csv 3,000 MB: fits (62%); F2-sql 3,000 MB: fits (62%); F64-NE 25,534 MB: fits (7%); F64-NE-csv 25,534 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  59ff6c07-aebe-46b6-b8b5-9ad2216819f2 TabularSequencePoint        649.1     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        640.6   218.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        632.2   218.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        628.7   218.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        150.2   163.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        148.3   147.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.8    28.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.6    28.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         41.6    28.4  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.1    19.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.3     0.0        0
                                    Sales.Order Number       TabularRefresh          7.6     0.0        0
```

## Log

```
2026-11-20T22:28:57Z run 20261120T222823Z-v26-330a: variant=v26-bad-dax data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T22:29:09Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T22:29:13Z F64: v26-bad-dax is 59ff6c07-aebe-46b6-b8b5-9ad2216819f2, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:29:29Z F64: model size in memory before the refresh: 66.2 MB
2026-11-20T22:29:29Z F64: refresh started, request a97fa8cb-52b9-4d99-a68a-dba461462d9f
2026-11-20T22:40:41Z F64: refresh refreshed (Completed) 
2026-11-20T22:40:41Z F64: monitoring database Monitoring KQL database
2026-11-20T22:42:17Z F64: ExecutionMetrics event found
2026-11-20T22:42:20Z F64: model size in memory right after the refresh: 700.0 MB
```
