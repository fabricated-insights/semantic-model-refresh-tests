# Harness run 20261121T093416Z-v26-52ac

- Task: refresh
- Variant: v26-bad-dax
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: ff4d6eca-d612-428c-be99-50e6997ac662
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,882 MB, Power Query 1,704 MB, duration 11 min, CPU 1,098 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request 807cb0b4-5889-404f-ba81-9a0e5d3380eb, 2026-11-21T09:37:27.013 to 2026-11-21T09:48:26.307, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v26-bad-dax on PPU data-10m-v1: refreshed, peak 2,673 MB (2026-11-21T00:19:43Z).
  - Peak change: -791 MB (-29.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 1,882 MB vs 1,963 MB (-81 MB), Power Query 1,704 MB vs 1,837 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 626 MB. The refresh may use the SKU maximum minus this: 101,774 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,440 MB: fits (77%); F16 4,494 MB: fits (42%); F32 9,614 MB: fits (20%); F64 24,974 MB: fits (8%); PPU 101,774 MB: fits (2%); F2-csv 2,440 MB: fits (77%); F2-sql 2,440 MB: fits (77%); F64-NE 24,974 MB: fits (8%); F64-NE-csv 24,974 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  2ee61d67-d165-40e2-b3c1-d06e2a600c8e TabularSequencePoint        637.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        628.4   204.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        621.0   204.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        617.1   204.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        142.8   155.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        140.8   140.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.6    27.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         46.9    27.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         42.8    27.0  1679846
                                                  <NA>               Commit         17.3     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.4    17.8        0
                                    Sales.Order Number       TabularRefresh          8.9     0.0        0
```

## Log

```
2026-11-21T09:36:41Z run 20261121T093416Z-v26-52ac: variant=v26-bad-dax data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T09:36:50Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T09:37:00Z PPU: v26-bad-dax is 2ee61d67-d165-40e2-b3c1-d06e2a600c8e, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T09:37:23Z PPU: model size in memory before the refresh: 625.7 MB
2026-11-21T09:37:26Z PPU: trace started (full)
2026-11-21T09:37:27Z PPU: refresh started, request 807cb0b4-5889-404f-ba81-9a0e5d3380eb
2026-11-21T09:48:38Z PPU: refresh refreshed (Completed) 
2026-11-21T09:49:10Z PPU: trace captured 587 events: ProgressReportEnd 555, ExecutionMetrics 22, CommandEnd 10
2026-11-21T09:49:11Z PPU: model size in memory right after the refresh: 700.0 MB
```
