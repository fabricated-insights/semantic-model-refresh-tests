# Harness run 20261120T230701Z-v29-330a

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a93542d6-d3a1-4f48-afbb-80fbdf0986b6
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,254 MB, Power Query 1,705 MB, duration 9 min, CPU 1,039 s, rows 25,506,840, model 656 MB (Backup step in SemanticModelLogs)
- Refresh request 42564ae1-90ff-4b33-aaff-25461a74e531, 2026-11-20T23:09:56.68 to 2026-11-20T23:19:08.617, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v29-keys-as-text on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 2,254 MB vs 1,841 MB (+413 MB), Power Query 1,705 MB vs 1,707 MB, model 656 MB vs 778 MB.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 25,506 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (76%); F16 5,026 MB: fits (45%); F32 10,146 MB: fits (22%); F64 25,506 MB: fits (9%); PPU 102,306 MB: fits (2%); F2-csv 2,972 MB: fits (76%); F2-sql 2,972 MB: fits (76%); F64-NE 25,506 MB: fits (9%); F64-NE-csv 25,506 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  8a2beb05-98b9-4e44-92de-799777abce23 TabularSequencePoint        535.5     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        498.3   257.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        489.1   256.9        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        487.1   256.8 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        125.2   125.2        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.3    28.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         41.5    28.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         37.9    28.3  1679846
                                    Sales.Order Number       TabularRefresh         35.6     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          9.1     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.3    16.2        0
                                         Customer.Name       TabularRefresh          6.8     0.0        0
```

## Log

```
2026-11-20T23:09:16Z run 20261120T230701Z-v29-330a: variant=v29-keys-as-text data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T23:09:28Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T23:09:32Z F64: v29-keys-as-text is 8a2beb05-98b9-4e44-92de-799777abce23, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:09:56Z F64: model size in memory before the refresh: 93.8 MB
2026-11-20T23:09:56Z F64: refresh started, request 42564ae1-90ff-4b33-aaff-25461a74e531
2026-11-20T23:19:38Z F64: refresh refreshed (Completed) 
2026-11-20T23:19:38Z F64: monitoring database Monitoring KQL database
2026-11-20T23:20:27Z F64: ExecutionMetrics event found
2026-11-20T23:21:02Z F64: model size in memory right after the refresh: 1147.6 MB
```
