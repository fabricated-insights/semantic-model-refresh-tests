# Harness run 20261121T042850Z-v24a-330a

- Task: refresh
- Variant: v24a-second-fact
- Data tag: data-10m-v1
- Targets: F64
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 247c2539-b923-4bbc-b02e-0a9497e01a30
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 2,280 MB, Power Query 2,075 MB, duration 10 min, CPU 1,208 s, rows 35,394,453, model 865 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 27e25f94-9979-4aad-ae75-40fb4cdad556, 2026-11-21T04:32:22.7 to 2026-11-21T04:42:20.357, workspace at 8b845aa, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v24a-second-fact on F64 data-10m-v1: refreshed, peak 2,900 MB (2026-11-20T22:03:28Z).
  - Peak change: -620 MB (-21.4%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-10m-v1 (2026-11-21T02:55:22Z): peak 2,280 MB vs 1,842 MB (+438 MB), Power Query 2,075 MB vs 1,706 MB, model 865 MB vs 700 MB.
- Model size in memory when the full refresh started: 865 MB. The refresh may use the SKU maximum minus this: 24,735 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,201 MB: OVER (104%); F16 4,255 MB: fits (54%); F32 9,375 MB: fits (24%); F64 24,735 MB: fits (9%); PPU 101,535 MB: fits (2%); F2-csv 2,201 MB: OVER (104%); F2-sql 2,201 MB: OVER (104%); F64-NE 24,735 MB: fits (9%); F64-NE-csv 24,735 MB: fits (9%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  bf8ceaed-631f-4d6e-8156-09b5c5ce253a TabularSequencePoint        572.2     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        564.6   185.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        556.6   185.4        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        553.3   185.3 23719935
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        129.0   141.7        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        127.2   127.2        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa       TabularRefresh        121.3    54.0        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa              Process        117.6    53.9        0
    Orders.Orders-94d3e280-e417-4d9d-ad5b-23ddbd1891fa             ReadData        116.9    53.8  9887613
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         50.0    26.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         45.9    26.8        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         42.2    26.3  1679846
```

## Log

```
2026-11-21T04:31:38Z run 20261121T042850Z-v24a-330a: variant=v24a-second-fact data_tag=data-10m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=330aa742-cad0-4cb4-8092-6c1904ff9048
2026-11-21T04:31:51Z F64: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T04:31:53Z F64: v24a-second-fact is bf8ceaed-631f-4d6e-8156-09b5c5ce253a, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T04:32:22Z F64: model size in memory before the refresh: 864.6 MB
2026-11-21T04:32:22Z F64: refresh started, request 27e25f94-9979-4aad-ae75-40fb4cdad556
2026-11-21T04:42:34Z F64: refresh refreshed (Completed) 
2026-11-21T04:42:34Z F64: monitoring database Monitoring KQL database
2026-11-21T04:44:10Z F64: ExecutionMetrics event found
2026-11-21T04:46:20Z F64: model size in memory right after the refresh: 864.6 MB
```
