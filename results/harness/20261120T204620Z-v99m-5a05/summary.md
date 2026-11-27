# Harness run 20261120T204620Z-v99m-5a05

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: e26b3fc3-4e1f-47ab-ae8b-bc8c3e8b262f
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 452 MB, Power Query 190 MB, duration 2 min, CPU 184 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request e8653d76-5deb-487d-90df-7cfc288466b8, 2026-11-20T20:48:56.96 to 2026-11-20T20:51:17.5, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99m-baseline-pq on F64-NE-csv data-1m-v1: refreshed, peak 794 MB (2026-11-20T19:45:23Z).
  - Peak change: -342 MB (-43.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T20:45:40Z): peak 452 MB vs 376 MB (+76 MB), Power Query 190 MB vs 193 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 136 MB. The refresh may use the SKU maximum minus this: 25,464 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,930 MB: fits (15%); F16 4,984 MB: fits (9%); F32 10,104 MB: fits (4%); F64 25,464 MB: fits (2%); PPU 102,264 MB: fits (0%); F2-csv 2,930 MB: fits (15%); F2-sql 2,930 MB: fits (15%); F64-NE 25,464 MB: fits (2%); F64-NE-csv 25,464 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint        130.6     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        122.8    21.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        120.9    20.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        120.5    20.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.1     9.3       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.8     6.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.6     1.8       0
                                                  Sales.Sales Line Label       TabularRefresh          5.3     5.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.5     1.7       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          4.4     1.6  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.5     0.6       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          2.5     0.1       0
```

## Log

```
2026-11-20T20:48:24Z run 20261120T204620Z-v99m-5a05: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T20:48:32Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T20:48:33Z F64-NE-csv: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T20:48:33Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T20:48:56Z F64-NE-csv: model size in memory before the refresh: 136.1 MB
2026-11-20T20:48:57Z F64-NE-csv: refresh started, request e8653d76-5deb-487d-90df-7cfc288466b8
2026-11-20T20:51:37Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T20:51:37Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T20:53:13Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T20:53:31Z F64-NE-csv: model size in memory right after the refresh: 136.1 MB
```
