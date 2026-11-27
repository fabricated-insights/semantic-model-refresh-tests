# Harness run 20261121T101929Z-v29-52ac

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 3a8ac121-fc0b-4e03-bb97-f262296c4f25
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,903 MB, Power Query 1,716 MB, duration 9 min, CPU 1,099 s, rows 25,506,840, model 656 MB (Backup step in XMLA trace)
- Refresh request a993d335-5fbd-427a-ac98-d4d4113385c9, 2026-11-21T10:22:44.043 to 2026-11-21T10:32:03.757, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v29-keys-as-text on PPU data-10m-v1: refreshed, peak 1,973 MB (2026-11-21T01:00:23Z).
  - Peak change: -70 MB (-3.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on PPU data-10m-v1 (2026-11-21T05:38:27Z): peak 1,903 MB vs 1,963 MB (-60 MB), Power Query 1,716 MB vs 1,837 MB, model 656 MB vs 778 MB.
- Model size in memory when the full refresh started: 878 MB. The refresh may use the SKU maximum minus this: 101,522 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,188 MB: fits (87%); F16 4,242 MB: fits (45%); F32 9,362 MB: fits (20%); F64 24,722 MB: fits (8%); PPU 101,522 MB: fits (2%); F2-csv 2,188 MB: fits (87%); F2-sql 2,188 MB: fits (87%); F64-NE 24,722 MB: fits (8%); F64-NE-csv 24,722 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  b73c5270-73fd-4a15-abcd-c363c7d08602 TabularSequencePoint        542.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        504.5   270.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        497.7   269.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        494.7   269.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        151.5   151.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         49.5    31.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.4    31.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         41.1    31.6  1679846
                                    Sales.Order Number       TabularRefresh         36.8     0.0        0
                                                  <NA>               Commit         12.4     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.9    18.1        0
                                         Customer.Name       TabularRefresh          8.1     0.0        0
```

## Log

```
2026-11-21T10:21:54Z run 20261121T101929Z-v29-52ac: variant=v29-keys-as-text data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T10:22:03Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T10:22:16Z PPU: v29-keys-as-text is b73c5270-73fd-4a15-abcd-c363c7d08602, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T10:22:40Z PPU: model size in memory before the refresh: 878.5 MB
2026-11-21T10:22:43Z PPU: trace started (full)
2026-11-21T10:22:44Z PPU: refresh started, request a993d335-5fbd-427a-ac98-d4d4113385c9
2026-11-21T10:32:25Z PPU: refresh refreshed (Completed) 
2026-11-21T10:32:56Z PPU: trace captured 564 events: ProgressReportEnd 532, ExecutionMetrics 22, CommandEnd 10
2026-11-21T10:32:57Z PPU: model size in memory right after the refresh: 1147.6 MB
```
