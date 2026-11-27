# Harness run 20261121T030130Z-v99m-52ac

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 50e1b930-f90f-4e2b-a909-65006e20e57f
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,717 MB, Power Query 1,409 MB, duration 11 min, CPU 1,226 s, rows 215,496,424, model 1,102 MB (Backup step in XMLA trace)
- Refresh request 1926bdab-1562-44ee-8d01-9db3014dff7e, 2026-11-21T03:05:02.93 to 2026-11-21T03:16:39.567, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v99m-baseline-pq on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 1,717 MB vs 1,841 MB (-124 MB), Power Query 1,409 MB vs 1,709 MB, model 1,102 MB vs 778 MB.
- Model size in memory when the full refresh started: 101 MB. The refresh may use the SKU maximum minus this: 102,299 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,965 MB: fits (58%); F16 5,019 MB: fits (34%); F32 10,139 MB: fits (17%); F64 25,499 MB: fits (7%); PPU 102,299 MB: fits (2%); F2-csv 2,965 MB: fits (58%); F2-sql 2,965 MB: fits (58%); F64-NE 25,499 MB: fits (7%); F64-NE-csv 25,499 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  3394eba6-7666-49c7-99a1-cd99723178be TabularSequencePoint        662.9     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        583.0   215.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        576.2   214.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        573.6   214.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        106.8   126.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        104.6   104.5        0
                                Sales.Sales Line Label       TabularRefresh         55.8    55.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.7    26.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.7    26.2        0
                                   Sales.Customer Name       TabularRefresh         41.5    35.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.0    25.7  1679846
                                                  <NA>               Commit         29.6     0.0     <NA>
```

## Log

```
2026-11-21T03:04:10Z run 20261121T030130Z-v99m-52ac: variant=v99m-baseline-pq data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T03:04:23Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T03:04:26Z PPU: v99m-baseline-pq is 3394eba6-7666-49c7-99a1-cd99723178be, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T03:04:59Z PPU: model size in memory before the refresh: 101.3 MB
2026-11-21T03:05:02Z PPU: trace started (full)
2026-11-21T03:05:03Z PPU: refresh started, request 1926bdab-1562-44ee-8d01-9db3014dff7e
2026-11-21T03:16:44Z PPU: refresh refreshed (Completed) 
2026-11-21T03:17:15Z PPU: trace captured 913 events: ProgressReportEnd 868, ExecutionMetrics 34, CommandEnd 11
2026-11-21T03:17:17Z PPU: model size in memory right after the refresh: 1033.2 MB
```
