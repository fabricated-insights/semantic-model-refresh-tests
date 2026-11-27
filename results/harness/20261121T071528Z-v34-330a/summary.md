# Harness run 20261121T071528Z-v34-330a

- Task: refresh
- Variant: v34-auto-date-time-no-date-table
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 63aeba8b-4ebd-4642-bffb-246f7b347272
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,245 MB, Power Query 2,799 MB, duration 12 min, CPU 1,173 s, rows 25,793,196, model 780 MB (Backup step in SemanticModelLogs)
- Refresh request 2dd4b6b2-28a5-45ef-9ce4-6af936e31ea9, 2026-11-21T07:18:43.077 to 2026-11-21T07:31:15.32, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v34-auto-date-time-no-date-table on F64 data-10m-v1: refreshed, peak 1,653 MB (2026-11-21T00:35:48Z).
  - Peak change: +1,592 MB (+96.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 3,245 MB vs 1,842 MB (+1,403 MB), Power Query 2,799 MB vs 1,706 MB, model 780 MB vs 700 MB.
- Model size in memory when the full refresh started: 703 MB. The refresh may use the SKU maximum minus this: 24,897 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,363 MB: OVER (137%); F16 4,417 MB: fits (73%); F32 9,537 MB: fits (34%); F64 24,897 MB: fits (13%); PPU 101,697 MB: fits (3%); F2-csv 2,363 MB: OVER (137%); F2-sql 2,363 MB: OVER (137%); F64-NE 24,897 MB: fits (13%); F64-NE-csv 24,897 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8876d3c4-cd50-45e6-b465-6758c70c6ca0 TabularSequencePoint        729.9     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        721.6   202.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        709.2   202.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        705.7   202.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        151.6   165.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        149.7   148.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         95.4    32.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         91.7    32.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         86.7    31.5  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         12.3     0.0        0
                                         Customer.Name       TabularRefresh         10.2     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.7    18.6        0
```

## Log

```
2026-11-21T07:18:01Z run 20261121T071528Z-v34-330a: variant=v34-auto-date-time-no-date-table data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T07:18:13Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T07:18:15Z F64: v34-auto-date-time-no-date-table is 8876d3c4-cd50-45e6-b465-6758c70c6ca0, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T07:18:42Z F64: model size in memory before the refresh: 703.3 MB
2026-11-21T07:18:43Z F64: refresh started, request 2dd4b6b2-28a5-45ef-9ce4-6af936e31ea9
2026-11-21T07:31:25Z F64: refresh refreshed (Completed) 
2026-11-21T07:31:25Z F64: monitoring database Monitoring KQL database
2026-11-21T07:32:14Z F64: ExecutionMetrics event found
2026-11-21T07:33:06Z F64: model size in memory right after the refresh: 703.3 MB
```
