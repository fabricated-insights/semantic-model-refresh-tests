# Harness run 20261121T181722Z-v24a-52ac

- Task: refresh
- Variant: v24a-second-fact
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 98ba264a-229c-4c07-8b20-d298315a5794
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 2,123 MB, Power Query 1,673 MB, duration 11 min, CPU 1,347 s, rows 35,394,453, model 1,165 MB (Backup step in XMLA trace)
- Refresh request 5a0d88b5-aa6f-4d36-888b-48224f483fe9, 2026-11-21T18:18:18.043 to 2026-11-21T18:29:25.673, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v24a-second-fact on PPU data-10m-v1: refreshed, peak 2,264 MB (2026-11-21T09:02:10Z).
  - Peak change: -141 MB (-6.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T15:07:20Z): peak 2,123 MB vs 1,650 MB (+473 MB), Power Query 1,673 MB vs 1,195 MB, model 1,165 MB vs 778 MB.
- Model size in memory when the full refresh started: 865 MB. The refresh may use the SKU maximum minus this: 101,535 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,201 MB: fits (96%); F16 4,255 MB: fits (50%); F32 9,375 MB: fits (23%); F64 24,735 MB: fits (9%); PPU 101,535 MB: fits (2%); F2-csv 2,201 MB: fits (96%); F2-sql 2,201 MB: fits (96%); F64-NE 24,735 MB: fits (9%); F64-NE-csv 24,735 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  b0358b26-6f81-4c1b-a470-0f781c76b094 TabularSequencePoint        640.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        633.6   189.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        626.6   189.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        623.2   189.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        152.4   164.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        150.3   149.9        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh        144.3    58.6        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process        142.1    58.5        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData        141.2    58.3  9887613
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         59.6    29.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         57.5    29.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         52.4    29.0  1679846
```

## Log

```
2026-11-21T18:17:45Z run 20261121T181722Z-v24a-52ac: variant=v24a-second-fact data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T18:17:55Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T18:17:56Z PPU: v24a-second-fact is b0358b26-6f81-4c1b-a470-0f781c76b094, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T18:18:14Z PPU: model size in memory before the refresh: 864.6 MB
2026-11-21T18:18:17Z PPU: trace started (full)
2026-11-21T18:18:18Z PPU: refresh started, request 5a0d88b5-aa6f-4d36-888b-48224f483fe9
2026-11-21T18:29:30Z PPU: refresh refreshed (Completed) 
2026-11-21T18:30:01Z PPU: trace captured 679 events: ProgressReportEnd 659, ExecutionMetrics 10, CommandEnd 10
2026-11-21T18:30:02Z PPU: model size in memory right after the refresh: 864.6 MB
```
