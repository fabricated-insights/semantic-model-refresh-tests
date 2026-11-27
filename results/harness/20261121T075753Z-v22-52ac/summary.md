# Harness run 20261121T075753Z-v22-52ac

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 85b80980-495a-43c1-934d-e101aa5b590c
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,009 MB, Power Query 1,900 MB, duration 15 min, CPU 1,456 s, rows 215,266,320, model 1,101 MB (Backup step in XMLA trace)
- Refresh request 08aeffac-456d-4a36-bdc0-820352d08c73, 2026-11-21T07:59:11.017 to 2026-11-21T08:14:52.623, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on PPU data-10m-v1: refreshed, peak 2,247 MB (2026-11-20T22:51:36Z).
  - Peak change: -238 MB (-10.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 2,009 MB vs 1,963 MB (+46 MB), Power Query 1,900 MB vs 1,837 MB, model 1,101 MB vs 778 MB.
- Model size in memory when the full refresh started: 933 MB. The refresh may use the SKU maximum minus this: 101,467 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,133 MB: fits (94%); F16 4,187 MB: fits (48%); F32 9,307 MB: fits (22%); F64 24,667 MB: fits (8%); PPU 101,467 MB: fits (2%); F2-csv 2,133 MB: fits (94%); F2-sql 2,133 MB: fits (94%); F64-NE 24,667 MB: fits (8%); F64-NE-csv 24,667 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  f04681eb-fd6e-44c2-902a-dad6c2273007 TabularSequencePoint        920.5     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        829.3   235.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        823.7   235.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        819.8   235.0 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        139.2   156.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        136.0   133.2        0
                                Sales.Sales Line Label       TabularRefresh         63.6    62.4        0
                                   Sales.Customer Name       TabularRefresh         52.1    45.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         43.1    25.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         40.5    25.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         36.5    25.3  1679846
                         Sales.Customer Lifetime Sales       TabularRefresh         28.4    21.1        0
```

## Log

```
2026-11-21T07:58:28Z run 20261121T075753Z-v22-52ac: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T07:58:37Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T07:58:49Z PPU: v22-dax-calc-columns is f04681eb-fd6e-44c2-902a-dad6c2273007, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T07:59:07Z PPU: model size in memory before the refresh: 933.4 MB
2026-11-21T07:59:10Z PPU: trace started (full)
2026-11-21T07:59:11Z PPU: refresh started, request 08aeffac-456d-4a36-bdc0-820352d08c73
2026-11-21T08:14:53Z PPU: refresh refreshed (Completed) 
2026-11-21T08:15:24Z PPU: trace captured 787 events: ProgressReportEnd 755, ExecutionMetrics 22, CommandEnd 10
2026-11-21T08:15:26Z PPU: model size in memory right after the refresh: 1030.5 MB
```
