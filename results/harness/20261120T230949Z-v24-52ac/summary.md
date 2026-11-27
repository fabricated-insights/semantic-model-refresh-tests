# Harness run 20261120T230949Z-v24-52ac

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 44ace7ca-72a9-44b8-89c3-62bded69ca18
- Refresh parallelism requested: 6

## PPU

- Result: **refreshed** 
- Peak 1,846 MB, Power Query 1,710 MB, duration 11 min, CPU 1,098 s, rows 25,506,840, model 778 MB (Backup step in XMLA trace)
- Refresh request 10db5645-656a-48f8-9ba8-affff7a61094, 2026-11-20T23:13:14.387 to 2026-11-20T23:24:05.497, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: XMLA trace ExecutionMetrics
- No earlier harness run of v24-bidirectional on PPU data-10m-v1.
- Against v00-baseline on PPU data-10m-v1 (2026-11-20T20:18:09Z): peak 1,846 MB vs 1,841 MB (+5 MB), Power Query 1,710 MB vs 1,709 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 102,334 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (62%); F16 5,054 MB: fits (37%); F32 10,174 MB: fits (18%); F64 25,534 MB: fits (7%); PPU 102,334 MB: fits (2%); F2-csv 3,000 MB: fits (62%); F2-sql 3,000 MB: fits (62%); F64-NE 25,534 MB: fits (7%); F64-NE-csv 25,534 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  396b5678-cec7-4bcd-98dc-b22a8c270567 TabularSequencePoint        632.0     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        624.2   203.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        615.8   203.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        612.7   203.0 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        146.7   159.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        144.8   143.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         51.6    28.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         48.7    28.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         44.4    27.5  1679846
                                                  <NA>               Commit         17.6     0.0     <NA>
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.2    19.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.3     0.0        0
```

## Log

```
2026-11-20T23:12:22Z run 20261120T230949Z-v24-52ac: variant=v24-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-20T23:12:37Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T23:12:44Z PPU: v24-bidirectional is 396b5678-cec7-4bcd-98dc-b22a8c270567, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:13:10Z PPU: model size in memory before the refresh: 66.2 MB
2026-11-20T23:13:14Z PPU: trace started (full)
2026-11-20T23:13:14Z PPU: refresh started, request 10db5645-656a-48f8-9ba8-affff7a61094
2026-11-20T23:24:26Z PPU: refresh refreshed (Completed) 
2026-11-20T23:24:57Z PPU: trace captured 590 events: ProgressReportEnd 556, ExecutionMetrics 23, CommandEnd 11
2026-11-20T23:24:58Z PPU: model size in memory right after the refresh: 700.0 MB
```
