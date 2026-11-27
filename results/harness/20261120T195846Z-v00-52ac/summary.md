# Harness run 20261120T195846Z-v00-52ac

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: d2848302-ac1e-4949-83a3-7e6a9e56ebd5
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,841 MB, Power Query 1,709 MB, duration 11 min, CPU 1,108 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request 42314fe0-9e11-432a-8ed0-bab01a256f69, 2026-11-20T20:05:56.077 to 2026-11-20T20:17:33.75, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v00-baseline on PPU data-10m-v1: refreshed, peak 1,834 MB (2026-11-18T11:14:13Z).
  - Peak change: +7 MB (+0.4%).
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 102,334 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (61%); F16 5,054 MB: fits (36%); F32 10,174 MB: fits (18%); F64 25,534 MB: fits (7%); PPU 102,334 MB: fits (2%); F2-csv 3,000 MB: fits (61%); F2-sql 3,000 MB: fits (61%); F64-NE 25,534 MB: fits (7%); F64-NE-csv 25,534 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  0eee6936-1906-41cc-ae01-289b0589e4e1 TabularSequencePoint        679.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        671.3   207.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        662.3   207.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        659.4   207.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        138.3   151.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        136.4   136.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         48.6    28.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.6    28.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         40.5    28.3  1679846
                                                  <NA>               Commit         17.0     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.6    18.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          9.0     0.0        0
```

## Log

```
2026-11-20T19:59:41Z run 20261120T195846Z-v00-52ac: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-20T19:59:49Z PPU: update from Git eb585e4bb20f00c4f5196dab488d2b31c10568a2 -> 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T20:05:27Z PPU: v00-baseline is 0eee6936-1906-41cc-ae01-289b0589e4e1, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T20:05:52Z PPU: model size in memory before the refresh: 66.2 MB
2026-11-20T20:05:56Z PPU: trace started (full)
2026-11-20T20:05:56Z PPU: refresh started, request 42314fe0-9e11-432a-8ed0-bab01a256f69
2026-11-20T20:17:38Z PPU: refresh refreshed (Completed) 
2026-11-20T20:18:09Z PPU: trace captured 589 events: ProgressReportEnd 556, ExecutionMetrics 22, CommandEnd 11
2026-11-20T20:18:10Z PPU: model size in memory right after the refresh: 700.0 MB
```
