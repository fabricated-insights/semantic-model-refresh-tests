# Harness run 20261121T002016Z-v27-52ac

- Task: refresh
- Variant: v27-high-cardinality-visuals
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: c868fe64-aedc-41f9-a9e7-f3e0938f832e
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,657 MB, Power Query 1,166 MB, duration 9 min, CPU 998 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request e017e620-08bc-47eb-a4bf-f596b86d89c6, 2026-11-21T00:23:21.137 to 2026-11-21T00:32:57.877, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v27-high-cardinality-visuals on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 1,657 MB vs 1,841 MB (-184 MB), Power Query 1,166 MB vs 1,709 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 102,334 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (55%); F16 5,054 MB: fits (33%); F32 10,174 MB: fits (16%); F64 25,534 MB: fits (6%); PPU 102,334 MB: fits (2%); F2-csv 3,000 MB: fits (55%); F2-sql 3,000 MB: fits (55%); F64-NE 25,534 MB: fits (6%); F64-NE-csv 25,534 MB: fits (6%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  c613573e-80fa-4597-8fae-8cbf73e69fa6 TabularSequencePoint        558.3     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        551.5   187.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        540.7   187.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        537.8   187.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        148.9   162.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        147.2   147.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.6    25.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         42.0    25.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         37.4    25.0  1679846
                                                  <NA>               Commit         15.4     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         10.7     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.1    18.2        0
```

## Log

```
2026-11-21T00:22:42Z run 20261121T002016Z-v27-52ac: variant=v27-high-cardinality-visuals data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T00:22:51Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T00:22:54Z PPU: v27-high-cardinality-visuals is c613573e-80fa-4597-8fae-8cbf73e69fa6, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:23:17Z PPU: model size in memory before the refresh: 66.2 MB
2026-11-21T00:23:21Z PPU: trace started (full)
2026-11-21T00:23:21Z PPU: refresh started, request e017e620-08bc-47eb-a4bf-f596b86d89c6
2026-11-21T00:33:02Z PPU: refresh refreshed (Completed) 
2026-11-21T00:33:33Z PPU: trace captured 590 events: ProgressReportEnd 556, ExecutionMetrics 23, CommandEnd 11
2026-11-21T00:33:35Z PPU: model size in memory right after the refresh: 700.0 MB
```
