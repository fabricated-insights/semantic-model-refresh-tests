# Harness run 20261121T102847Z-v22-330a

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: afbad52d-906a-4d0c-9fcd-cb692838663f
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,399 MB, Power Query 1,746 MB, duration 11 min, CPU 1,258 s, rows 215,266,320, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 3d372059-a43c-404c-afc8-e0e033d35ccf, 2026-11-21T10:31:40.163 to 2026-11-21T10:43:27.78, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64 data-10m-v1: refreshed, peak 2,539 MB (2026-11-21T03:58:59Z).
  - Peak change: -140 MB (-5.5%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 2,399 MB vs 1,649 MB (+750 MB), Power Query 1,746 MB vs 1,417 MB, model 1,030 MB vs 778 MB.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 24,570 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,036 MB: OVER (118%); F16 4,090 MB: fits (59%); F32 9,210 MB: fits (26%); F64 24,570 MB: fits (10%); PPU 101,370 MB: fits (2%); F2-csv 2,036 MB: OVER (118%); F2-sql 2,036 MB: OVER (118%); F64-NE 24,570 MB: fits (10%); F64-NE-csv 24,570 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  683e80a5-7d57-493c-a708-3a0b8ce5350c TabularSequencePoint        682.8     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        602.5   203.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        595.7   203.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        592.3   203.1 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        138.8   159.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        136.3   136.1        0
                                Sales.Sales Line Label       TabularRefresh         55.1    54.6        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         46.9    26.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         44.6    26.1        0
                                   Sales.Customer Name       TabularRefresh         41.7    35.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.5    25.5  1679846
                         Sales.Customer Lifetime Sales       TabularRefresh         22.6    17.6        0
```

## Log

```
2026-11-21T10:31:00Z run 20261121T102847Z-v22-330a: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T10:31:13Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T10:31:15Z F64: v22-dax-calc-columns is 683e80a5-7d57-493c-a708-3a0b8ce5350c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T10:31:40Z F64: model size in memory before the refresh: 1030.5 MB
2026-11-21T10:31:40Z F64: refresh started, request 3d372059-a43c-404c-afc8-e0e033d35ccf
2026-11-21T10:43:52Z F64: refresh refreshed (Completed) 
2026-11-21T10:43:52Z F64: monitoring database Monitoring KQL database
2026-11-21T10:44:41Z F64: ExecutionMetrics event found
2026-11-21T10:46:51Z F64: model size in memory right after the refresh: 1030.5 MB
```
