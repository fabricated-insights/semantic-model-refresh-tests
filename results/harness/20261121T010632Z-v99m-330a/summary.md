# Harness run 20261121T010632Z-v99m-330a

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: eb75669c-c7da-47a3-9490-386967f1207c
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,532 MB, Power Query 1,877 MB, duration 11 min, CPU 1,201 s, rows 215,496,424, model 1,033 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 37d070d9-90ee-4452-a4ca-d2e84b8a962a, 2026-11-21T01:09:55.853 to 2026-11-21T01:20:59.76, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99m-baseline-pq on F64 data-10m-v1.
- Against v00-baseline on F64 data-10m-v1 (2026-11-20T20:11:20Z): peak 2,532 MB vs 1,841 MB (+691 MB), Power Query 1,877 MB vs 1,707 MB, model 1,033 MB vs 778 MB.
- Model size in memory when the full refresh started: 101 MB. The refresh may use the SKU maximum minus this: 25,499 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,965 MB: fits (85%); F16 5,019 MB: fits (50%); F32 10,139 MB: fits (25%); F64 25,499 MB: fits (10%); PPU 102,299 MB: fits (2%); F2-csv 2,965 MB: fits (85%); F2-sql 2,965 MB: fits (85%); F64-NE 25,499 MB: fits (10%); F64-NE-csv 25,499 MB: fits (10%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  653e733e-f558-46e8-a7e4-42a4c2c8fddd TabularSequencePoint        641.2     0.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        567.1   209.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        559.2   209.6        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        556.6   209.6 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        111.3   130.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        109.0   108.9        0
                                Sales.Sales Line Label       TabularRefresh         52.9    52.5        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         45.5    26.4        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         43.1    26.4        0
                                   Sales.Customer Name       TabularRefresh         42.2    36.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         39.0    25.9  1679846
                         Sales.Customer Lifetime Sales       TabularRefresh         19.8    15.0        0
```

## Log

```
2026-11-21T01:09:13Z run 20261121T010632Z-v99m-330a: variant=v99m-baseline-pq data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T01:09:27Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T01:09:32Z F64: v99m-baseline-pq is 653e733e-f558-46e8-a7e4-42a4c2c8fddd, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:09:55Z F64: model size in memory before the refresh: 101.3 MB
2026-11-21T01:09:56Z F64: refresh started, request 37d070d9-90ee-4452-a4ca-d2e84b8a962a
2026-11-21T01:21:07Z F64: refresh refreshed (Completed) 
2026-11-21T01:21:08Z F64: monitoring database Monitoring KQL database
2026-11-21T01:21:57Z F64: ExecutionMetrics event found
2026-11-21T01:24:08Z F64: model size in memory right after the refresh: 1033.2 MB
```
