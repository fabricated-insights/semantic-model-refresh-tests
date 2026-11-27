# Harness run 20261121T060037Z-v29-330a

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: d0026330-d10e-4781-8c12-41c75c0c80d1
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,267 MB, Power Query 1,597 MB, duration 11 min, CPU 1,211 s, rows 25,506,840, model 656 MB (Backup step in SemanticModelLogs)
- Refresh request d31a4bb7-1997-482a-87aa-fc15b09abd86, 2026-11-21T06:06:15.483 to 2026-11-21T06:17:14.53, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v29-keys-as-text on F64 data-10m-v1: refreshed, peak 2,254 MB (2026-11-20T23:21:01Z).
  - Peak change: +13 MB (+0.6%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,267 MB vs 1,842 MB (+425 MB), Power Query 1,597 MB vs 1,706 MB, model 656 MB vs 700 MB.
- Model size in memory when the full refresh started: 1,148 MB. The refresh may use the SKU maximum minus this: 24,452 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,918 MB: OVER (118%); F16 3,972 MB: fits (57%); F32 9,092 MB: fits (25%); F64 24,452 MB: fits (9%); PPU 101,252 MB: fits (2%); F2-csv 1,918 MB: OVER (118%); F2-sql 1,918 MB: OVER (118%); F64-NE 24,452 MB: fits (9%); F64-NE-csv 24,452 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8a2beb05-98b9-4e44-92de-799777abce23 TabularSequencePoint        640.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        599.7   280.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        591.7   280.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        588.8   280.4 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        140.3   139.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         63.1    31.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         60.2    31.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         56.3    31.2  1679846
                                    Sales.Order Number       TabularRefresh         39.4     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         10.3    19.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          7.9     0.0        0
                                         Customer.Name       TabularRefresh          7.8     0.0        0
```

## Log

```
2026-11-21T06:05:24Z run 20261121T060037Z-v29-330a: variant=v29-keys-as-text data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T06:05:36Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T06:05:39Z F64: v29-keys-as-text is 8a2beb05-98b9-4e44-92de-799777abce23, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T06:06:15Z F64: model size in memory before the refresh: 1147.6 MB
2026-11-21T06:06:15Z F64: refresh started, request d31a4bb7-1997-482a-87aa-fc15b09abd86
2026-11-21T06:17:27Z F64: refresh refreshed (Completed) 
2026-11-21T06:17:27Z F64: monitoring database Monitoring KQL database
2026-11-21T06:19:03Z F64: ExecutionMetrics event found
2026-11-21T06:19:06Z F64: model size in memory right after the refresh: 1147.6 MB
```
