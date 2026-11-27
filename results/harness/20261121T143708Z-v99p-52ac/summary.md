# Harness run 20261121T143708Z-v99p-52ac

- Task: refresh
- Variant: v99p-high-cardinality
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b4505f60-b390-4735-98e2-5fac4adab316
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,924 MB, Power Query 1,782 MB, duration 12 min, CPU 1,326 s, rows 215,521,995, model 1,751 MB (Backup step in XMLA trace)
- Refresh request 6e14e630-3041-40fc-b83d-34b53b37bdd0, 2026-11-21T14:38:44.583 to 2026-11-21T14:51:53.34, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v99p-high-cardinality on PPU data-10m-v1: refreshed, peak 2,925 MB (2026-11-21T05:22:05Z).
  - Peak change: -1 MB (-0.0%).
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 2,924 MB vs 1,963 MB (+961 MB), Power Query 1,782 MB vs 1,837 MB, model 1,751 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,375 MB. The refresh may use the SKU maximum minus this: 100,025 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 691 MB: OVER (423%); F16 2,745 MB: OVER (107%); F32 7,865 MB: fits (37%); F64 23,225 MB: fits (13%); PPU 100,025 MB: fits (3%); F2-csv 691 MB: OVER (423%); F2-sql 691 MB: OVER (423%); F64-NE 23,225 MB: fits (13%); F64-NE-csv 23,225 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  7bc682e3-1008-458e-bb4b-0c0ce9e874f9 TabularSequencePoint        748.9     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        676.8   242.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        669.3   242.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        667.3   242.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         92.1   113.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         89.6    89.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         53.5    29.8        0
                                Sales.Sales Line Label       TabularRefresh         51.4    51.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         50.4    29.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         46.1    29.2  1679846
                                   Sales.Customer Name       TabularRefresh         38.7    33.5        0
                                                  <NA>               Commit         37.2     0.0     <NA>
```

## Log

```
2026-11-21T14:37:46Z run 20261121T143708Z-v99p-52ac: variant=v99p-high-cardinality data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T14:37:56Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T14:38:22Z PPU: v99p-high-cardinality is 7bc682e3-1008-458e-bb4b-0c0ce9e874f9, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T14:38:41Z PPU: model size in memory before the refresh: 2374.6 MB
2026-11-21T14:38:44Z PPU: trace started (full)
2026-11-21T14:38:44Z PPU: refresh started, request 6e14e630-3041-40fc-b83d-34b53b37bdd0
2026-11-21T14:51:56Z PPU: refresh refreshed (Completed) 
2026-11-21T14:52:27Z PPU: trace captured 964 events: ProgressReportEnd 944, ExecutionMetrics 10, CommandEnd 10
2026-11-21T14:52:29Z PPU: model size in memory right after the refresh: 2471.7 MB
```
