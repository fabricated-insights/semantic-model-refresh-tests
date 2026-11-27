# Harness run 20261121T054519Z-v28-330a

- Task: refresh
- Variant: v28-types-all-text
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b165633f-2971-4f0f-9e4c-648b7dbbc941
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,081 MB, Power Query 1,786 MB, duration 9 min, CPU 1,092 s, rows 25,506,840, model 657 MB (Backup step in SemanticModelLogs)
- Refresh request 2c129ab3-0e25-4a51-a350-d4c7e7c6d6c0, 2026-11-21T05:48:02.73 to 2026-11-21T05:57:11.96, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v28-types-all-text on F64 data-10m-v1: refreshed, peak 1,922 MB (2026-11-20T23:06:14Z).
  - Peak change: +159 MB (+8.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,081 MB vs 1,842 MB (+239 MB), Power Query 1,786 MB vs 1,706 MB, model 657 MB vs 700 MB.
- Model size in memory when the full refresh started: 1,176 MB. The refresh may use the SKU maximum minus this: 24,424 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,890 MB: OVER (110%); F16 3,944 MB: fits (53%); F32 9,064 MB: fits (23%); F64 24,424 MB: fits (9%); PPU 101,224 MB: fits (2%); F2-csv 1,890 MB: OVER (110%); F2-sql 1,890 MB: OVER (110%); F64-NE 24,424 MB: fits (9%); F64-NE-csv 24,424 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  bc793114-53e1-4476-8e50-c4b0c5b15603 TabularSequencePoint        532.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        495.7   308.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        488.3   308.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        486.2   308.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        113.2   113.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         43.5    30.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         41.2    30.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.3    30.3  1679846
                                    Sales.Order Number       TabularRefresh         35.4     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.3    18.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          7.3     0.0        0
                                         Customer.Name       TabularRefresh          6.6     0.0        0
```

## Log

```
2026-11-21T05:47:24Z run 20261121T054519Z-v28-330a: variant=v28-types-all-text data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T05:47:37Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T05:47:39Z F64: v28-types-all-text is bc793114-53e1-4476-8e50-c4b0c5b15603, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T05:48:02Z F64: model size in memory before the refresh: 1176.2 MB
2026-11-21T05:48:02Z F64: refresh started, request 2c129ab3-0e25-4a51-a350-d4c7e7c6d6c0
2026-11-21T05:57:14Z F64: refresh refreshed (Completed) 
2026-11-21T05:57:14Z F64: monitoring database Monitoring KQL database
2026-11-21T05:59:51Z F64: ExecutionMetrics event found
2026-11-21T05:59:54Z F64: model size in memory right after the refresh: 1176.2 MB
```
