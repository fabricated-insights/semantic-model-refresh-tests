# Harness run 20261121T234127Z-v99p-52ac

- Task: refresh
- Variant: v99p-high-cardinality
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 5834b515-a5f5-411f-a31c-265f4b087d77
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,925 MB, Power Query 1,194 MB, duration 13 min, CPU 1,328 s, rows 215,521,995, model 1,751 MB (Backup step in XMLA trace)
- Refresh request bbc2e5a8-5e50-4f18-96a9-7d4ebe84da02, 2026-11-21T23:42:34.41 to 2026-11-21T23:55:49.827, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99p-high-cardinality on PPU data-10m-v1: refreshed, peak 2,924 MB (2026-11-21T14:52:27Z).
  - Peak change: +1 MB (+0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 2,925 MB vs 1,650 MB (+1,275 MB), Power Query 1,194 MB vs 1,195 MB, model 1,751 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,472 MB. The refresh may use the SKU maximum minus this: 99,928 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 594 MB: OVER (492%); F16 2,648 MB: OVER (110%); F32 7,768 MB: fits (38%); F64 23,128 MB: fits (13%); PPU 99,928 MB: fits (3%); F2-csv 594 MB: OVER (492%); F2-sql 594 MB: OVER (492%); F64-NE 23,128 MB: fits (13%); F64-NE-csv 23,128 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  7bc682e3-1008-458e-bb4b-0c0ce9e874f9 TabularSequencePoint        757.3     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        683.4   240.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        675.8   240.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        674.0   240.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         93.7   115.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         91.0    90.7        0
                                Sales.Sales Line Label       TabularRefresh         52.1    51.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.0    25.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.1    25.6        0
                                   Sales.Customer Name       TabularRefresh         41.1    35.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.1    25.1  1679846
                                                  <NA>               Commit         36.6     0.0     <NA>
```

## Log

```
2026-11-21T23:42:02Z run 20261121T234127Z-v99p-52ac: variant=v99p-high-cardinality data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T23:42:12Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T23:42:13Z PPU: v99p-high-cardinality is 7bc682e3-1008-458e-bb4b-0c0ce9e874f9, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T23:42:30Z PPU: model size in memory before the refresh: 2471.7 MB
2026-11-21T23:42:34Z PPU: trace started (full)
2026-11-21T23:42:34Z PPU: refresh started, request bbc2e5a8-5e50-4f18-96a9-7d4ebe84da02
2026-11-21T23:56:16Z PPU: refresh refreshed (Completed) 
2026-11-21T23:56:48Z PPU: trace captured 964 events: ProgressReportEnd 944, ExecutionMetrics 10, CommandEnd 10
2026-11-21T23:56:49Z PPU: model size in memory right after the refresh: 2471.7 MB
```
