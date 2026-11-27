# Harness run 20261121T000602Z-v26-52ac

- Task: refresh
- Variant: v26-bad-dax
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 23151f39-a24f-4a1f-abab-113cb99a63a5
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,673 MB, Power Query 2,185 MB, duration 10 min, CPU 1,013 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request 4482191c-ffba-40f5-8df9-09e3ba7d317d, 2026-11-21T00:09:00.72 to 2026-11-21T00:18:54.613, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v26-bad-dax on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 2,673 MB vs 1,841 MB (+832 MB), Power Query 2,185 MB vs 1,709 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 102,334 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (89%); F16 5,054 MB: fits (53%); F32 10,174 MB: fits (26%); F64 25,534 MB: fits (10%); PPU 102,334 MB: fits (3%); F2-csv 3,000 MB: fits (89%); F2-sql 3,000 MB: fits (89%); F64-NE 25,534 MB: fits (10%); F64-NE-csv 25,534 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  2ee61d67-d165-40e2-b3c1-d06e2a600c8e TabularSequencePoint        574.1     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        566.9   179.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        561.5   179.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        558.3   179.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        145.8   158.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        144.0   143.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         54.7    27.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         52.3    27.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         48.0    26.9  1679846
                                                  <NA>               Commit         16.4     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.8    18.5        0
                                         Customer.Name       TabularRefresh          6.9     0.0        0
```

## Log

```
2026-11-21T00:08:17Z run 20261121T000602Z-v26-52ac: variant=v26-bad-dax data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T00:08:30Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T00:08:34Z PPU: v26-bad-dax is 2ee61d67-d165-40e2-b3c1-d06e2a600c8e, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:08:57Z PPU: model size in memory before the refresh: 66.2 MB
2026-11-21T00:09:00Z PPU: trace started (full)
2026-11-21T00:09:00Z PPU: refresh started, request 4482191c-ffba-40f5-8df9-09e3ba7d317d
2026-11-21T00:19:12Z PPU: refresh refreshed (Completed) 
2026-11-21T00:19:43Z PPU: trace captured 590 events: ProgressReportEnd 556, ExecutionMetrics 23, CommandEnd 11
2026-11-21T00:19:45Z PPU: model size in memory right after the refresh: 700.0 MB
```
