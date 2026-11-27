# Harness run 20261121T130500Z-v31-330a

- Task: refresh
- Variant: v31-calc-columns-row
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: ff07303f-fee9-4644-9f6f-403d55dda2fc
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,623 MB, Power Query 1,320 MB, duration 8 min, CPU 923 s, rows 784,544,760, model 2,940 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request e1014d4a-2bac-4923-8822-4aafde60570c, 2026-11-21T13:08:07.2 to 2026-11-21T13:16:27.05, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v31-calc-columns-row on F64 data-10m-v1: refreshed, peak 3,623 MB (2026-11-21T06:45:14Z).
  - Peak change: +0 MB (+0.0%).
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 3,623 MB vs 1,649 MB (+1,974 MB), Power Query 1,320 MB vs 1,417 MB, model 2,940 MB vs 778 MB.
- Model size in memory when the full refresh started: 2,940 MB. The refresh may use the SKU maximum minus this: 22,660 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 126 MB: OVER (2864%); F16 2,180 MB: OVER (166%); F32 7,300 MB: fits (50%); F64 22,660 MB: fits (16%); PPU 99,460 MB: fits (4%); F2-csv 126 MB: OVER (2864%); F2-sql 126 MB: OVER (2864%); F64-NE 22,660 MB: fits (16%); F64-NE-csv 22,660 MB: fits (16%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  3c4e1e09-8d9a-4ac4-b01e-178c2d6bae18 TabularSequencePoint        465.9     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        349.3   134.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        345.4   134.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        343.7   134.0 23719935
                                  Sales.Order Line Key       TabularRefresh         82.8    22.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         49.8    80.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         46.9    46.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         25.1    13.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         23.2    13.6        0
                                   Sales.Customer Name       TabularRefresh         23.2    20.3        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         21.1    13.3  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment         17.3    31.1        0
```

## Log

```
2026-11-21T13:07:27Z run 20261121T130500Z-v31-330a: variant=v31-calc-columns-row data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T13:07:39Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T13:07:41Z F64: v31-calc-columns-row is 3c4e1e09-8d9a-4ac4-b01e-178c2d6bae18, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T13:08:07Z F64: model size in memory before the refresh: 2939.5 MB
2026-11-21T13:08:07Z F64: refresh started, request e1014d4a-2bac-4923-8822-4aafde60570c
2026-11-21T13:16:48Z F64: refresh refreshed (Completed) 
2026-11-21T13:16:48Z F64: monitoring database Monitoring KQL database
2026-11-21T13:17:07Z F64: ExecutionMetrics event found
2026-11-21T13:19:17Z F64: model size in memory right after the refresh: 2939.5 MB
```
