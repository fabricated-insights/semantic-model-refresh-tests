# Harness run 20261121T001952Z-v34-330a

- Task: refresh
- Variant: v34-auto-date-time-no-date-table
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 21a87586-8995-40de-a173-5df85b31c4b8
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,653 MB, Power Query 1,195 MB, duration 10 min, CPU 1,079 s, rows 25,793,196, model 780 MB (Backup step in SemanticModelLogs)
- Refresh request 4fcbf269-9826-4fb2-bce2-71749f527a3a, 2026-11-21T00:22:58.933 to 2026-11-21T00:33:40.987, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v34-auto-date-time-no-date-table on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 1,653 MB vs 1,841 MB (-188 MB), Power Query 1,195 MB vs 1,707 MB, model 780 MB vs 778 MB.
- Model size in memory when the full refresh started: 70 MB. The refresh may use the SKU maximum minus this: 25,530 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,996 MB: fits (55%); F16 5,050 MB: fits (33%); F32 10,170 MB: fits (16%); F64 25,530 MB: fits (6%); PPU 102,330 MB: fits (2%); F2-csv 2,996 MB: fits (55%); F2-sql 2,996 MB: fits (55%); F64-NE 25,530 MB: fits (6%); F64-NE-csv 25,530 MB: fits (6%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8876d3c4-cd50-45e6-b465-6758c70c6ca0 TabularSequencePoint        621.5     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        612.8   202.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        604.7   202.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        601.5   202.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        147.1   159.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        145.4   145.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.8    27.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.0    27.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.8    26.9  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.1    17.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          7.9     0.0        0
                                    Sales.Order Number       TabularRefresh          7.8     0.0        0
```

## Log

```
2026-11-21T00:22:16Z run 20261121T001952Z-v34-330a: variant=v34-auto-date-time-no-date-table data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T00:22:28Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T00:22:32Z F64: v34-auto-date-time-no-date-table is 8876d3c4-cd50-45e6-b465-6758c70c6ca0, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:22:58Z F64: model size in memory before the refresh: 70.3 MB
2026-11-21T00:22:59Z F64: refresh started, request 4fcbf269-9826-4fb2-bce2-71749f527a3a
2026-11-21T00:34:11Z F64: refresh refreshed (Completed) 
2026-11-21T00:34:11Z F64: monitoring database Monitoring KQL database
2026-11-21T00:35:47Z F64: ExecutionMetrics event found
2026-11-21T00:35:50Z F64: model size in memory right after the refresh: 703.3 MB
```
