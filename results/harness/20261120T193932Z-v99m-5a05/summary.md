# Harness run 20261120T193932Z-v99m-5a05

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 9d70094e-474a-43f6-b0e9-cc0ceefcaffa
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 794 MB, Power Query 770 MB, duration 2 min, CPU 181 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request 6bcbcfa6-3700-4580-b80b-f0977a0b4af4, 2026-11-20T19:40:33.66 to 2026-11-20T19:42:52.33, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64-NE-csv data-1m-v1: refreshed, peak 453 MB (2026-11-20T18:38:37Z).
  - Peak change: +341 MB (+75.3%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T19:38:43Z): peak 794 MB vs 373 MB (+421 MB), Power Query 770 MB vs 190 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 136 MB. The refresh may use the SKU maximum minus this: 25,464 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,930 MB: fits (27%); F16 4,984 MB: fits (16%); F32 10,104 MB: fits (8%); F64 25,464 MB: fits (3%); PPU 102,264 MB: fits (1%); F2-csv 2,930 MB: fits (27%); F2-sql 2,930 MB: fits (27%); F64-NE 25,464 MB: fits (3%); F64-NE-csv 25,464 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint        129.5     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        122.0    20.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        121.4    20.6       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        121.1    20.5 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.6     8.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.4     6.3       0
                                                  Sales.Sales Line Label       TabularRefresh          5.3     5.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.2     1.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.6     1.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          4.4     1.6  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          2.1     0.8       0
                                                     Sales.Customer Name       TabularRefresh          2.0     1.7       0
```

## Log

```
2026-11-20T19:40:07Z run 20261120T193932Z-v99m-5a05: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T19:40:14Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T19:40:15Z F64-NE-csv: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T19:40:17Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T19:40:33Z F64-NE-csv: model size in memory before the refresh: 136.1 MB
2026-11-20T19:40:33Z F64-NE-csv: refresh started, request 6bcbcfa6-3700-4580-b80b-f0977a0b4af4
2026-11-20T19:43:14Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T19:43:14Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T19:44:50Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T19:45:24Z F64-NE-csv: model size in memory right after the refresh: 136.1 MB
```
