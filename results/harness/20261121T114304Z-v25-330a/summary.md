# Harness run 20261121T114304Z-v25-330a

- Task: refresh
- Variant: v25-many-to-many
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: ae499098-a62d-4e38-92be-3a11f07f0202
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,540 MB, Power Query 1,902 MB, duration 6 min, CPU 682 s, rows 42,305,300, model 859 MB (Backup step in SemanticModelLogs)
- Refresh request 97de6610-729b-4104-9aca-4487728a6ef0, 2026-11-21T11:44:13.193 to 2026-11-21T11:50:18.727, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v25-many-to-many on F64 data-10m-v1: refreshed, peak 2,224 MB (2026-11-21T05:14:10Z).
  - Peak change: +316 MB (+14.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T09:51:00Z): peak 2,540 MB vs 1,649 MB (+891 MB), Power Query 1,902 MB vs 1,417 MB, model 859 MB vs 778 MB.
- Model size in memory when the full refresh started: 750 MB. The refresh may use the SKU maximum minus this: 24,850 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,316 MB: OVER (110%); F16 4,370 MB: fits (58%); F32 9,490 MB: fits (27%); F64 24,850 MB: fits (10%); PPU 101,650 MB: fits (2%); F2-csv 2,316 MB: OVER (110%); F2-sql 2,316 MB: OVER (110%); F64-NE 24,850 MB: fits (10%); F64-NE-csv 24,850 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                                  93317245-89ef-4014-abe3-f82efec8ba78 TabularSequencePoint        351.2     0.0        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        347.0   110.9        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        341.5   110.9        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        340.6   110.9 23719935
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637       TabularRefresh         69.8    37.8        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637              Process         68.0    37.8        0
Customer Segment.Customer Segment-dbaeade0-9f07-402d-9d2e-42c32fdcb637             ReadData         67.8    37.8 16798460
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         54.9    64.0        0
                      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         53.7    53.7        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         25.7    13.7        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         23.9    13.7        0
                Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         22.0    13.4  1679846
```

## Log

```
2026-11-21T11:43:42Z run 20261121T114304Z-v25-330a: variant=v25-many-to-many data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T11:43:53Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T11:43:55Z F64: v25-many-to-many is 93317245-89ef-4014-abe3-f82efec8ba78, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T11:44:13Z F64: model size in memory before the refresh: 750.1 MB
2026-11-21T11:44:13Z F64: refresh started, request 97de6610-729b-4104-9aca-4487728a6ef0
2026-11-21T11:50:24Z F64: refresh refreshed (Completed) 
2026-11-21T11:50:24Z F64: monitoring database Monitoring KQL database
2026-11-21T11:52:00Z F64: ExecutionMetrics event found
2026-11-21T11:52:02Z F64: model size in memory right after the refresh: 750.1 MB
```
