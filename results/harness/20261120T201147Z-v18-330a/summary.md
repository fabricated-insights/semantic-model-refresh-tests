# Harness run 20261120T201147Z-v18-330a

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: efb040f8-1f6f-495c-be03-72e52f076daa
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,290 MB, Power Query 2,702 MB, duration 9 min, CPU 1,057 s, rows 25,507,430, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 4f4cc79f-e723-4bb4-8594-d1417a308f6d, 2026-11-20T20:12:53.257 to 2026-11-20T20:22:32.907, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v18-pq-10m-summary on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 3,290 MB vs 1,841 MB (+1,449 MB), Power Query 2,702 MB vs 1,707 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: OVER (110%); F16 5,054 MB: fits (65%); F32 10,174 MB: fits (32%); F64 25,534 MB: fits (13%); PPU 102,334 MB: fits (3%); F2-csv 3,000 MB: OVER (110%); F2-sql 3,000 MB: OVER (110%); F64-NE 25,534 MB: fits (13%); F64-NE-csv 25,534 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  488c2f22-ab75-4ac9-87fa-79b129d25c49 TabularSequencePoint        559.6     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        552.4   183.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        545.8   183.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        543.6   183.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        116.3   129.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        114.5   114.3        0
                 Store Year Summary.Store Year Summary       TabularRefresh         84.6     0.1        0
                 Store Year Summary.Store Year Summary           ExecuteSql         84.4     0.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         51.4    26.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         47.3    26.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         43.4    26.2  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.1    18.1        0
```

## Log

```
2026-11-20T20:12:22Z run 20261120T201147Z-v18-330a: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T20:12:35Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T20:12:37Z F64: v18-pq-10m-summary is 488c2f22-ab75-4ac9-87fa-79b129d25c49, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T20:12:53Z F64: model size in memory before the refresh: 66.2 MB
2026-11-20T20:12:53Z F64: refresh started, request 4f4cc79f-e723-4bb4-8594-d1417a308f6d
2026-11-20T20:22:35Z F64: refresh refreshed (Completed) 
2026-11-20T20:22:35Z F64: monitoring database Monitoring KQL database
2026-11-20T20:24:10Z F64: ExecutionMetrics event found
2026-11-20T20:24:13Z F64: model size in memory right after the refresh: 700.0 MB
```
