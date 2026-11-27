# Harness run 20261121T004744Z-v29-52ac

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: fa3c70cd-aee9-4b34-9ed7-2ce05015fd9a
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,973 MB, Power Query 1,703 MB, duration 8 min, CPU 1,010 s, rows 25,506,840, model 656 MB (Backup step in XMLA trace)
- Refresh request 74d0460d-bc5c-4b71-9a5d-83a76ea0cc2b, 2026-11-21T00:50:41.02 to 2026-11-21T00:59:25.053, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v29-keys-as-text on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 1,973 MB vs 1,841 MB (+132 MB), Power Query 1,703 MB vs 1,709 MB, model 656 MB vs 778 MB.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 102,306 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (66%); F16 5,026 MB: fits (39%); F32 10,146 MB: fits (19%); F64 25,506 MB: fits (8%); PPU 102,306 MB: fits (2%); F2-csv 2,972 MB: fits (66%); F2-sql 2,972 MB: fits (66%); F64-NE 25,506 MB: fits (8%); F64-NE-csv 25,506 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  b73c5270-73fd-4a15-abcd-c363c7d08602 TabularSequencePoint        508.5     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        473.5   245.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        465.4   245.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        463.9   244.9 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        129.9   129.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.4    27.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         40.4    27.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         36.6    27.3  1679846
                                    Sales.Order Number       TabularRefresh         33.4     0.0        0
                                                  <NA>               Commit         12.7     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.0    17.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.0     0.0        0
```

## Log

```
2026-11-21T00:50:00Z run 20261121T004744Z-v29-52ac: variant=v29-keys-as-text data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T00:50:11Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T00:50:15Z PPU: v29-keys-as-text is b73c5270-73fd-4a15-abcd-c363c7d08602, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:50:37Z PPU: model size in memory before the refresh: 93.8 MB
2026-11-21T00:50:40Z PPU: trace started (full)
2026-11-21T00:50:41Z PPU: refresh started, request 74d0460d-bc5c-4b71-9a5d-83a76ea0cc2b
2026-11-21T00:59:52Z PPU: refresh refreshed (Completed) 
2026-11-21T01:00:23Z PPU: trace captured 567 events: ProgressReportEnd 533, ExecutionMetrics 23, CommandEnd 11
2026-11-21T01:00:24Z PPU: model size in memory right after the refresh: 1147.6 MB
```
