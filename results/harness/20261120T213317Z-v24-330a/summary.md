# Harness run 20261120T213317Z-v24-330a

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 961b2cfc-2a2f-43e7-a182-eb236b953fec
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,787 MB, Power Query 1,325 MB, duration 10 min, CPU 1,094 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 8a7308e0-9db6-40a0-8069-b3811e8bdb39, 2026-11-20T21:36:06.497 to 2026-11-20T21:46:29.077, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v24-bidirectional on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 1,787 MB vs 1,841 MB (-54 MB), Power Query 1,325 MB vs 1,707 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (60%); F16 5,054 MB: fits (35%); F32 10,174 MB: fits (18%); F64 25,534 MB: fits (7%); PPU 102,334 MB: fits (2%); F2-csv 3,000 MB: fits (60%); F2-sql 3,000 MB: fits (60%); F64-NE 25,534 MB: fits (7%); F64-NE-csv 25,534 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  6b149a33-ae47-4ec8-8d3a-22bfd227d31b TabularSequencePoint        602.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        594.9   202.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        589.0   202.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        585.0   202.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        169.9   182.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        168.1   167.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         50.7    28.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         48.6    28.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         43.3    28.2  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.7    18.4        0
                                         Customer.Name       TabularRefresh          8.2     0.0        0
                                      Customer.Address       TabularRefresh          6.9     0.0        0
```

## Log

```
2026-11-20T21:35:23Z run 20261120T213317Z-v24-330a: variant=v24-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T21:35:40Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T21:35:43Z F64: v24-bidirectional is 6b149a33-ae47-4ec8-8d3a-22bfd227d31b, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T21:36:06Z F64: model size in memory before the refresh: 66.2 MB
2026-11-20T21:36:06Z F64: refresh started, request 8a7308e0-9db6-40a0-8069-b3811e8bdb39
2026-11-20T21:46:48Z F64: refresh refreshed (Completed) 
2026-11-20T21:46:48Z F64: monitoring database Monitoring KQL database
2026-11-20T21:47:38Z F64: ExecutionMetrics event found
2026-11-20T21:47:41Z F64: model size in memory right after the refresh: 700.0 MB
```
