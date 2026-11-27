# Harness run 20261120T221810Z-v25-330a

- Task: refresh
- Variant: v25-many-to-many
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: ac7680c0-7360-44ea-82d4-37f268820460
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,261 MB, Power Query 1,869 MB, duration 6 min, CPU 721 s, rows 42,305,300, model 859 MB (Backup step in SemanticModelLogs)
- Refresh request 35ee6317-d4be-4a8b-a88c-bb4160a667b4, 2026-11-20T22:19:19.667 to 2026-11-20T22:25:30.933, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v25-many-to-many on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 2,261 MB vs 1,841 MB (+420 MB), Power Query 1,869 MB vs 1,707 MB, model 859 MB vs 778 MB.
- Model size in memory when the full refresh started: 71 MB. The refresh may use the SKU maximum minus this: 25,529 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,995 MB: fits (75%); F16 5,049 MB: fits (45%); F32 10,169 MB: fits (22%); F64 25,529 MB: fits (9%); PPU 102,329 MB: fits (2%); F2-csv 2,995 MB: fits (75%); F2-sql 2,995 MB: fits (75%); F64-NE 25,529 MB: fits (9%); F64-NE-csv 25,529 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                                  93317245-89ef-4014-abe3-f82efec8ba78 TabularSequencePoint        358.0     0.0        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        354.1   123.3        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        350.1   123.2        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        349.0   123.2 23719935
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637       TabularRefresh         73.3    44.7        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637              Process         71.3    44.7        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637             ReadData         71.0    44.7 16798460
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         55.2    62.8        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         54.0    54.0        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         28.8    16.9        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         26.9    16.8        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         24.9    16.5  1679846
```

## Log

```
2026-11-20T22:18:46Z run 20261120T221810Z-v25-330a: variant=v25-many-to-many data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T22:18:59Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T22:19:03Z F64: v25-many-to-many is 93317245-89ef-4014-abe3-f82efec8ba78, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:19:19Z F64: model size in memory before the refresh: 70.6 MB
2026-11-20T22:19:19Z F64: refresh started, request 35ee6317-d4be-4a8b-a88c-bb4160a667b4
2026-11-20T22:26:01Z F64: refresh refreshed (Completed) 
2026-11-20T22:26:01Z F64: monitoring database Monitoring KQL database
2026-11-20T22:27:36Z F64: ExecutionMetrics event found
2026-11-20T22:27:38Z F64: model size in memory right after the refresh: 750.1 MB
```
