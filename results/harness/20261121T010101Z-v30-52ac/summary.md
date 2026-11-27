# Harness run 20261121T010101Z-v30-52ac

- Task: refresh
- Variant: v30-double-instead-of-fixed
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b70a4bf5-1590-400f-aaa0-08a007028d50
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,351 MB, Power Query 1,765 MB, duration 9 min, CPU 1,043 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request d29b0d31-fb0e-47c6-95d3-6cdd95df3220, 2026-11-21T01:05:13.89 to 2026-11-21T01:14:46.073, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v30-double-instead-of-fixed on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 2,351 MB vs 1,841 MB (+510 MB), Power Query 1,765 MB vs 1,709 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 102,334 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (78%); F16 5,054 MB: fits (47%); F32 10,174 MB: fits (23%); F64 25,534 MB: fits (9%); PPU 102,334 MB: fits (2%); F2-csv 3,000 MB: fits (78%); F2-sql 3,000 MB: fits (78%); F64-NE 25,534 MB: fits (9%); F64-NE-csv 25,534 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  9e47cacd-824d-4e24-8998-6f639088fddf TabularSequencePoint        550.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        541.9   215.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        535.5   215.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        531.8   215.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        153.4   167.3        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        151.5   151.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         54.8    29.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         52.3    29.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         46.5    28.7  1679846
                                                  <NA>               Commit         18.2     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.2    19.4        0
                                         Customer.Name       TabularRefresh          8.2     0.0        0
```

## Log

```
2026-11-21T01:04:29Z run 20261121T010101Z-v30-52ac: variant=v30-double-instead-of-fixed data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T01:04:39Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T01:04:42Z PPU: v30-double-instead-of-fixed is 9e47cacd-824d-4e24-8998-6f639088fddf, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:05:08Z PPU: model size in memory before the refresh: 66.4 MB
2026-11-21T01:05:13Z PPU: trace started (full)
2026-11-21T01:05:14Z PPU: refresh started, request d29b0d31-fb0e-47c6-95d3-6cdd95df3220
2026-11-21T01:14:55Z PPU: refresh refreshed (Completed) 
2026-11-21T01:15:26Z PPU: trace captured 590 events: ProgressReportEnd 556, ExecutionMetrics 23, CommandEnd 11
2026-11-21T01:15:28Z PPU: model size in memory right after the refresh: 700.7 MB
```
