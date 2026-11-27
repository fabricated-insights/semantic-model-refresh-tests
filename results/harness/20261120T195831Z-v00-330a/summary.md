# Harness run 20261120T195831Z-v00-330a

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: f6455fa1-b5ac-4738-ab92-d18de72fc8a6
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,841 MB, Power Query 1,707 MB, duration 10 min, CPU 995 s, rows 25,506,840, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request 95f5cf26-6a96-4fc9-bd56-8cd063a7f5b6, 2026-11-20T19:59:46.973 to 2026-11-20T20:10:07.393, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v00-baseline on F64 data-10m-v1: refreshed, peak 1,650 MB (2026-11-13T08:43:01Z).
  - Peak change: +191 MB (+11.6%). **FLAG: peak changed by more than 1%**
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (61%); F16 5,054 MB: fits (36%); F32 10,174 MB: fits (18%); F64 25,534 MB: fits (7%); PPU 102,334 MB: fits (2%); F2-csv 3,000 MB: fits (61%); F2-sql 3,000 MB: fits (61%); F64-NE 25,534 MB: fits (7%); F64-NE-csv 25,534 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec     Rows
                                    aee1f825-0998-43ef-9b7c-fa80d819f127 TabularSequencePoint        600.4     0.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        592.7   186.3        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        557.5   186.3        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        555.3   186.2 23719935
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        128.7   140.5        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        126.9   126.7        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         76.0    28.6        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.7    28.6        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         41.7    28.1  1679846
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh         29.5     0.6        0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh         29.1     0.0        0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh         29.1     0.1        0
```

## Log

```
2026-11-20T19:59:18Z run 20261120T195831Z-v00-330a: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-20T19:59:28Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-20T19:59:30Z F64: v00-baseline is aee1f825-0998-43ef-9b7c-fa80d819f127, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T19:59:46Z F64: model size in memory before the refresh: 66.2 MB
2026-11-20T19:59:47Z F64: refresh started, request 95f5cf26-6a96-4fc9-bd56-8cd063a7f5b6
2026-11-20T20:10:29Z F64: refresh refreshed (Completed) 
2026-11-20T20:10:29Z F64: monitoring database Monitoring KQL database
2026-11-20T20:11:19Z F64: ExecutionMetrics event found
2026-11-20T20:11:21Z F64: model size in memory right after the refresh: 700.0 MB
```
