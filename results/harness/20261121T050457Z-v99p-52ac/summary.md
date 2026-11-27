# Harness run 20261121T050457Z-v99p-52ac

- Task: refresh
- Variant: v99p-high-cardinality
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 2900961d-39a7-49ad-86c6-6170c2fe0794
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,925 MB, Power Query 1,871 MB, duration 14 min, CPU 1,485 s, rows 215,521,995, model 1,751 MB (Backup step in XMLA trace)
- Refresh request fe5c998a-c375-4afa-b0b3-091a4594c756, 2026-11-21T05:06:21.443 to 2026-11-21T05:21:13.88, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v99p-high-cardinality on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 2,925 MB vs 1,841 MB (+1,084 MB), Power Query 1,871 MB vs 1,709 MB, model 1,751 MB vs 778 MB.
- Model size in memory when the full refresh started: 174 MB. The refresh may use the SKU maximum minus this: 102,226 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,892 MB: OVER (101%); F16 4,946 MB: fits (59%); F32 10,066 MB: fits (29%); F64 25,426 MB: fits (12%); PPU 102,226 MB: fits (3%); F2-csv 2,892 MB: OVER (101%); F2-sql 2,892 MB: OVER (101%); F64-NE 25,426 MB: fits (12%); F64-NE-csv 25,426 MB: fits (12%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  7bc682e3-1008-458e-bb4b-0c0ce9e874f9 TabularSequencePoint        848.9     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        768.6   273.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        760.5   273.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        758.4   273.0 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        107.9   131.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        105.1   104.9        0
                                Sales.Sales Line Label       TabularRefresh         58.9    58.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         55.7    29.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         51.1    29.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         46.7    29.2  1679846
                                   Sales.Customer Name       TabularRefresh         41.0    35.3        0
                                                  <NA>               Commit         40.8     0.0     <NA>
```

## Log

```
2026-11-21T05:05:43Z run 20261121T050457Z-v99p-52ac: variant=v99p-high-cardinality data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T05:05:53Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T05:05:58Z PPU: v99p-high-cardinality is 7bc682e3-1008-458e-bb4b-0c0ce9e874f9, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T05:06:17Z PPU: model size in memory before the refresh: 174.2 MB
2026-11-21T05:06:21Z PPU: trace started (full)
2026-11-21T05:06:21Z PPU: refresh started, request fe5c998a-c375-4afa-b0b3-091a4594c756
2026-11-21T05:21:34Z PPU: refresh refreshed (Completed) 
2026-11-21T05:22:05Z PPU: trace captured 990 events: ProgressReportEnd 945, ExecutionMetrics 34, CommandEnd 11
2026-11-21T05:22:06Z PPU: model size in memory right after the refresh: 2471.7 MB
```
