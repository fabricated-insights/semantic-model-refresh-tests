# Harness run 20261121T183035Z-v24b-52ac

- Task: refresh
- Variant: v24b-second-fact-bidirectional
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b29cfeeb-e566-4a34-9856-7aa2e1800e16
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,125 MB, Power Query 1,899 MB, duration 10 min, CPU 1,220 s, rows 35,394,453, model 1,165 MB (Backup step in XMLA trace)
- Refresh request dbbebe4f-f5f6-4ce1-9d02-d8da1adf77c1, 2026-11-21T18:31:42.007 to 2026-11-21T18:41:40.203, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v24b-second-fact-bidirectional on PPU data-10m-v1: refreshed, peak 3,059 MB (2026-11-21T09:17:53Z).
  - Peak change: -934 MB (-30.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 2,125 MB vs 1,650 MB (+475 MB), Power Query 1,899 MB vs 1,195 MB, model 1,165 MB vs 778 MB.
- Model size in memory when the full refresh started: 865 MB. The refresh may use the SKU maximum minus this: 101,535 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,201 MB: fits (97%); F16 4,255 MB: fits (50%); F32 9,375 MB: fits (23%); F64 24,735 MB: fits (9%); PPU 101,535 MB: fits (2%); F2-csv 2,201 MB: fits (97%); F2-sql 2,201 MB: fits (97%); F64-NE 24,735 MB: fits (9%); F64-NE-csv 24,735 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  2b9c7b82-fae8-4534-8106-25e802c59a13 TabularSequencePoint        575.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        568.3   180.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        560.6   180.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        557.6   180.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        155.0   167.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        153.2   152.9        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh        115.5    52.3        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process        112.6    52.3        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData        111.8    52.1  9887613
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         47.2    24.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.8    24.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.2    24.3  1679846
```

## Log

```
2026-11-21T18:31:09Z run 20261121T183035Z-v24b-52ac: variant=v24b-second-fact-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T18:31:18Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T18:31:20Z PPU: v24b-second-fact-bidirectional is 2b9c7b82-fae8-4534-8106-25e802c59a13, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T18:31:38Z PPU: model size in memory before the refresh: 864.6 MB
2026-11-21T18:31:41Z PPU: trace started (full)
2026-11-21T18:31:42Z PPU: refresh started, request dbbebe4f-f5f6-4ce1-9d02-d8da1adf77c1
2026-11-21T18:41:53Z PPU: refresh refreshed (Completed) 
2026-11-21T18:42:24Z PPU: trace captured 679 events: ProgressReportEnd 659, ExecutionMetrics 10, CommandEnd 10
2026-11-21T18:42:25Z PPU: model size in memory right after the refresh: 864.6 MB
```
