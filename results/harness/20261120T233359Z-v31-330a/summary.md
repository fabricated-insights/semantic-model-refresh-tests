# Harness run 20261120T233359Z-v31-330a

- Task: refresh
- Variant: v31-calc-columns-row
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 355dfdd9-1b87-42d9-acd7-f8c63c97184d
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,624 MB, Power Query 1,194 MB, duration 8 min, CPU 915 s, rows 784,544,760, model 2,940 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 2452131d-421f-43f7-83ed-8ddf512b6545, 2026-11-20T23:37:21.92 to 2026-11-20T23:45:42.033, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v31-calc-columns-row on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 3,624 MB vs 1,841 MB (+1,783 MB), Power Query 1,194 MB vs 1,707 MB, model 2,940 MB vs 778 MB.
- Model size in memory when the full refresh started: 234 MB. The refresh may use the SKU maximum minus this: 25,366 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,832 MB: OVER (128%); F16 4,886 MB: fits (74%); F32 10,006 MB: fits (36%); F64 25,366 MB: fits (14%); PPU 102,166 MB: fits (4%); F2-csv 2,832 MB: OVER (128%); F2-sql 2,832 MB: OVER (128%); F64-NE 25,366 MB: fits (14%); F64-NE-csv 25,366 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  3c4e1e09-8d9a-4ac4-b01e-178c2d6bae18 TabularSequencePoint        465.6     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        349.2   130.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        341.4   130.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        340.0   130.8 23719935
                                  Sales.Order Line Key       TabularRefresh         83.4    22.8        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         47.9    79.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         45.0    44.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         35.3    13.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         23.0    13.3        0
                                   Sales.Customer Name       TabularRefresh         22.4    19.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         21.2    13.0  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         17.5    31.1        0
```

## Log

```
2026-11-20T23:36:34Z run 20261120T233359Z-v31-330a: variant=v31-calc-columns-row data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T23:36:50Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T23:36:54Z F64: v31-calc-columns-row is 3c4e1e09-8d9a-4ac4-b01e-178c2d6bae18, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:37:21Z F64: model size in memory before the refresh: 233.5 MB
2026-11-20T23:37:22Z F64: refresh started, request 2452131d-421f-43f7-83ed-8ddf512b6545
2026-11-20T23:46:03Z F64: refresh refreshed (Completed) 
2026-11-20T23:46:04Z F64: monitoring database Monitoring KQL database
2026-11-20T23:47:40Z F64: ExecutionMetrics event found
2026-11-20T23:49:54Z F64: model size in memory right after the refresh: 2939.5 MB
```
