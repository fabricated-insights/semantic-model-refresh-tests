# Harness run 20261121T120658Z-v27-330a

- Task: refresh
- Variant: v27-high-cardinality-visuals
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: eab9ed06-09bb-439d-84c7-b9d507df2837
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,493 MB, Power Query 1,906 MB, duration 6 min, CPU 587 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 6ba8a3a5-d439-4554-9f76-aa2db4e8794c, 2026-11-21T12:10:09.053 to 2026-11-21T12:16:29, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v27-high-cardinality-visuals on F64 data-10m-v1: refreshed, peak 2,300 MB (2026-11-21T05:44:50Z).
  - Peak change: +193 MB (+8.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 2,493 MB vs 1,649 MB (+844 MB), Power Query 1,906 MB vs 1,417 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 24,900 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,366 MB: OVER (105%); F16 4,420 MB: fits (56%); F32 9,540 MB: fits (26%); F64 24,900 MB: fits (10%); PPU 101,700 MB: fits (2%); F2-csv 2,366 MB: OVER (105%); F2-sql 2,366 MB: OVER (105%); F64-NE 24,900 MB: fits (10%); F64-NE-csv 24,900 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec      Rows
                  65980d29-ea56-4b4c-9a03-d5c7d50cb6db TabularSequencePoint        365.5     0.0         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        361.4   106.9         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        358.4   106.9         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        357.4   106.9  23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         59.0    68.5         0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         57.7    57.7         0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         27.0    13.8         0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         25.7    13.7         0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         23.7    13.5   1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          5.9    11.1         0
                                         Customer.Name       TabularRefresh          3.8     0.0         0
                  65980d29-ea56-4b4c-9a03-d5c7d50cb6db               Backup          3.6     0.3 815657453
```

## Log

```
2026-11-21T12:09:27Z run 20261121T120658Z-v27-330a: variant=v27-high-cardinality-visuals data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T12:09:41Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T12:09:42Z F64: v27-high-cardinality-visuals is 65980d29-ea56-4b4c-9a03-d5c7d50cb6db, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T12:10:08Z F64: model size in memory before the refresh: 700.0 MB
2026-11-21T12:10:09Z F64: refresh started, request 6ba8a3a5-d439-4554-9f76-aa2db4e8794c
2026-11-21T12:16:50Z F64: refresh refreshed (Completed) 
2026-11-21T12:16:50Z F64: monitoring database Monitoring KQL database
2026-11-21T12:18:25Z F64: ExecutionMetrics event found
2026-11-21T12:18:27Z F64: model size in memory right after the refresh: 700.0 MB
```
