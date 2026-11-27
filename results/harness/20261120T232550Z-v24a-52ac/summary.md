# Harness run 20261120T232550Z-v24a-52ac

- Task: refresh
- Variant: v24a-second-fact
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b2e387e9-476b-4b42-abc6-d4065527ef1f
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,395 MB, Power Query 2,194 MB, duration 10 min, CPU 1,199 s, rows 35,394,453, model 1,165 MB (Backup step in XMLA trace)
- Refresh request e499e852-0127-4cdf-953c-95eb9ae81858, 2026-11-20T23:27:01.937 to 2026-11-20T23:36:55.56, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v24a-second-fact on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 2,395 MB vs 1,841 MB (+554 MB), Power Query 2,194 MB vs 1,709 MB, model 1,165 MB vs 778 MB.
- Model size in memory when the full refresh started: 82 MB. The refresh may use the SKU maximum minus this: 102,318 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,984 MB: fits (80%); F16 5,038 MB: fits (48%); F32 10,158 MB: fits (24%); F64 25,518 MB: fits (9%); PPU 102,318 MB: fits (2%); F2-csv 2,984 MB: fits (80%); F2-sql 2,984 MB: fits (80%); F64-NE 25,518 MB: fits (9%); F64-NE-csv 25,518 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  b0358b26-6f81-4c1b-a470-0f781c76b094 TabularSequencePoint        572.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        564.5   186.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        555.5   186.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        553.2   186.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        128.3   140.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        126.6   126.5        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh        116.5    51.7        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process        113.0    51.7        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData        112.2    51.5  9887613
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.1    26.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         46.0    26.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         42.3    25.5  1679846
```

## Log

```
2026-11-20T23:26:27Z run 20261120T232550Z-v24a-52ac: variant=v24a-second-fact data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-20T23:26:37Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T23:26:40Z PPU: v24a-second-fact is b0358b26-6f81-4c1b-a470-0f781c76b094, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:26:58Z PPU: model size in memory before the refresh: 82.4 MB
2026-11-20T23:27:01Z PPU: trace started (full)
2026-11-20T23:27:02Z PPU: refresh started, request e499e852-0127-4cdf-953c-95eb9ae81858
2026-11-20T23:37:14Z PPU: refresh refreshed (Completed) 
2026-11-20T23:37:45Z PPU: trace captured 694 events: ProgressReportEnd 660, ExecutionMetrics 23, CommandEnd 11
2026-11-20T23:37:46Z PPU: model size in memory right after the refresh: 864.6 MB
```
