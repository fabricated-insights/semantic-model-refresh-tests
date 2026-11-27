# Harness run 20261121T034204Z-v22-330a

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: aadd67d4-4157-446c-8024-f0ce8f23cf7a
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,539 MB, Power Query 1,886 MB, duration 12 min, CPU 1,284 s, rows 215,266,320, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 5f46bbcf-e1d2-4d4f-8968-2ecdf63377ec, 2026-11-21T03:43:03.483 to 2026-11-21T03:55:03.07, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64 data-10m-v1: refreshed, peak 2,443 MB (2026-11-20T21:17:47Z).
  - Peak change: +96 MB (+3.9%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,539 MB vs 1,842 MB (+697 MB), Power Query 1,886 MB vs 1,706 MB, model 1,030 MB vs 700 MB.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 24,570 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,036 MB: OVER (125%); F16 4,090 MB: fits (62%); F32 9,210 MB: fits (28%); F64 24,570 MB: fits (10%); PPU 101,370 MB: fits (3%); F2-csv 2,036 MB: OVER (125%); F2-sql 2,036 MB: OVER (125%); F64-NE 24,570 MB: fits (10%); F64-NE-csv 24,570 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  683e80a5-7d57-493c-a708-3a0b8ce5350c TabularSequencePoint        692.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        616.0   201.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        609.3   201.5        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        605.6   201.5 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        139.2   160.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        136.5   136.3        0
                                Sales.Sales Line Label       TabularRefresh         54.4    53.9        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         52.8    27.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         49.6    27.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         44.5    26.7  1679846
                                   Sales.Customer Name       TabularRefresh         42.7    36.4        0
                         Sales.Customer Lifetime Sales       TabularRefresh         21.3    16.3        0
```

## Log

```
2026-11-21T03:42:30Z run 20261121T034204Z-v22-330a: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T03:42:43Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T03:42:46Z F64: v22-dax-calc-columns is 683e80a5-7d57-493c-a708-3a0b8ce5350c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T03:43:03Z F64: model size in memory before the refresh: 1030.5 MB
2026-11-21T03:43:03Z F64: refresh started, request 5f46bbcf-e1d2-4d4f-8968-2ecdf63377ec
2026-11-21T03:55:16Z F64: refresh refreshed (Completed) 
2026-11-21T03:55:16Z F64: monitoring database Monitoring KQL database
2026-11-21T03:56:51Z F64: ExecutionMetrics event found
2026-11-21T03:59:01Z F64: model size in memory right after the refresh: 1030.5 MB
```
