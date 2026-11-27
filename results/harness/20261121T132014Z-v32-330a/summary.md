# Harness run 20261121T132014Z-v32-330a

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 7651e097-1b76-4a27-861f-4fb45b8cc416
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 4,502 MB, Power Query 1,625 MB, duration 11 min, CPU 1,339 s, rows 252,452,475, model 3,071 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 8ee9a7b1-295e-4b86-9e33-bc969aee2ea0, 2026-11-21T13:21:17.99 to 2026-11-21T13:33:14.447, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v32-calc-columns-aggregate on F64 data-10m-v1: refreshed, peak 4,502 MB (2026-11-21T07:02:00Z).
  - Peak change: +0 MB (+0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 4,502 MB vs 1,649 MB (+2,853 MB), Power Query 1,625 MB vs 1,417 MB, model 3,071 MB vs 778 MB.
- Model size in memory when the full refresh started: 3,071 MB. The refresh may use the SKU maximum minus this: 22,529 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 -5 MB: OVER (-97870%); F16 2,049 MB: OVER (220%); F32 7,169 MB: fits (63%); F64 22,529 MB: fits (20%); PPU 99,329 MB: fits (5%); F2-csv -5 MB: OVER (-97870%); F2-sql -5 MB: OVER (-97870%); F64-NE 22,529 MB: fits (20%); F64-NE-csv 22,529 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint        674.2     0.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        594.9   203.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        589.4   203.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        586.6   203.2 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        115.3   135.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        112.9   112.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.2    26.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.4    26.5        0
                          Sales.Line Share Of Customer       TabularRefresh         43.7    24.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.2    26.1  1679846
                                     Sales.Order Total       TabularRefresh         32.6    19.9        0
                             Sales.Line Share Of Order       TabularRefresh         32.0    16.5        0
```

## Log

```
2026-11-21T13:20:47Z run 20261121T132014Z-v32-330a: variant=v32-calc-columns-aggregate data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T13:20:59Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T13:21:01Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T13:21:17Z F64: model size in memory before the refresh: 3070.6 MB
2026-11-21T13:21:18Z F64: refresh started, request 8ee9a7b1-295e-4b86-9e33-bc969aee2ea0
2026-11-21T13:33:30Z F64: refresh refreshed (Completed) 
2026-11-21T13:33:30Z F64: monitoring database Monitoring KQL database
2026-11-21T13:34:20Z F64: ExecutionMetrics event found
2026-11-21T13:36:30Z F64: model size in memory right after the refresh: 3070.6 MB
```
