# Harness run 20261120T233833Z-v24b-52ac

- Task: refresh
- Variant: v24b-second-fact-bidirectional
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 69ddc547-a4fb-4600-90a7-29f98d5140d0
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,997 MB, Power Query 2,320 MB, duration 10 min, CPU 1,215 s, rows 35,394,453, model 1,165 MB (Backup step in XMLA trace)
- Refresh request 2573adca-8e47-41d9-aa78-0c00fed6dbf3, 2026-11-20T23:41:38.297 to 2026-11-20T23:51:31.407, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v24b-second-fact-bidirectional on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 2,997 MB vs 1,841 MB (+1,156 MB), Power Query 2,320 MB vs 1,709 MB, model 1,165 MB vs 778 MB.
- Model size in memory when the full refresh started: 82 MB. The refresh may use the SKU maximum minus this: 102,318 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,984 MB: OVER (100%); F16 5,038 MB: fits (59%); F32 10,158 MB: fits (30%); F64 25,518 MB: fits (12%); PPU 102,318 MB: fits (3%); F2-csv 2,984 MB: OVER (100%); F2-sql 2,984 MB: OVER (100%); F64-NE 25,518 MB: fits (12%); F64-NE-csv 25,518 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  2b9c7b82-fae8-4534-8106-25e802c59a13 TabularSequencePoint        570.5     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        563.2   186.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        556.1   186.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        553.0   186.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        138.0   150.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        136.3   136.0        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh        118.0    52.6        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process        114.6    52.5        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData        113.8    52.4  9887613
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.4    26.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         46.9    26.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         42.2    26.2  1679846
```

## Log

```
2026-11-20T23:40:57Z run 20261120T233833Z-v24b-52ac: variant=v24b-second-fact-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-20T23:41:06Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T23:41:10Z PPU: v24b-second-fact-bidirectional is 2b9c7b82-fae8-4534-8106-25e802c59a13, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:41:34Z PPU: model size in memory before the refresh: 82.4 MB
2026-11-20T23:41:38Z PPU: trace started (full)
2026-11-20T23:41:38Z PPU: refresh started, request 2573adca-8e47-41d9-aa78-0c00fed6dbf3
2026-11-20T23:51:50Z PPU: refresh refreshed (Completed) 
2026-11-20T23:52:21Z PPU: trace captured 694 events: ProgressReportEnd 660, ExecutionMetrics 23, CommandEnd 11
2026-11-20T23:52:22Z PPU: model size in memory right after the refresh: 864.6 MB
```
