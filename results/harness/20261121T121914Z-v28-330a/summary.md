# Harness run 20261121T121914Z-v28-330a

- Task: refresh
- Variant: v28-types-all-text
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 038dbe14-217d-4e10-bb80-7e4908e14687
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,922 MB, Power Query 1,707 MB, duration 9 min, CPU 1,094 s, rows 25,506,840, model 657 MB (Backup step in SemanticModelLogs)
- Refresh request aa008dd3-a292-4702-96b3-4130ad138200, 2026-11-21T12:22:09.297 to 2026-11-21T12:31:17.057, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v28-types-all-text on F64 data-10m-v1: refreshed, peak 2,081 MB (2026-11-21T05:59:52Z).
  - Peak change: -159 MB (-7.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 1,922 MB vs 1,649 MB (+273 MB), Power Query 1,707 MB vs 1,417 MB, model 657 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,176 MB. The refresh may use the SKU maximum minus this: 24,424 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 1,890 MB: OVER (102%); F16 3,944 MB: fits (49%); F32 9,064 MB: fits (21%); F64 24,424 MB: fits (8%); PPU 101,224 MB: fits (2%); F2-csv 1,890 MB: OVER (102%); F2-sql 1,890 MB: OVER (102%); F64-NE 24,424 MB: fits (8%); F64-NE-csv 24,424 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  bc793114-53e1-4476-8e50-c4b0c5b15603 TabularSequencePoint        531.7     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        496.5   308.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        489.0   308.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        487.4   308.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        111.5   111.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.1    30.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         41.3    30.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         38.3    30.7  1679846
                                    Sales.Order Number       TabularRefresh         33.5     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          8.6    16.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          7.4     0.0        0
                                         Customer.Name       TabularRefresh          6.5     0.0        0
```

## Log

```
2026-11-21T12:21:31Z run 20261121T121914Z-v28-330a: variant=v28-types-all-text data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T12:21:43Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T12:21:45Z F64: v28-types-all-text is bc793114-53e1-4476-8e50-c4b0c5b15603, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T12:22:09Z F64: model size in memory before the refresh: 1176.2 MB
2026-11-21T12:22:09Z F64: refresh started, request aa008dd3-a292-4702-96b3-4130ad138200
2026-11-21T12:31:21Z F64: refresh refreshed (Completed) 
2026-11-21T12:31:21Z F64: monitoring database Monitoring KQL database
2026-11-21T12:33:57Z F64: ExecutionMetrics event found
2026-11-21T12:34:00Z F64: model size in memory right after the refresh: 1176.2 MB
```
