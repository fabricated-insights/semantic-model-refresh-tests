# Harness run 20261120T201832Z-v99o-5a05

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 29f2e0dd-f000-4ca0-9176-649e540dcd02
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 7,338 MB, Power Query 7,006 MB, duration 8 min, CPU 642 s, rows 21,583,972, model 100 MB (Backup step in SemanticModelLogs)
- Refresh request 85096721-5a9f-49a7-b455-00db3e9d32bb, 2026-11-20T20:19:37.15 to 2026-11-20T20:28:07.43, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99o-sorts on F64-NE-csv data-1m-v1: refreshed, peak 7,340 MB (2026-11-20T19:24:04Z).
  - Peak change: -2 MB (-0.0%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T19:38:43Z): peak 7,338 MB vs 373 MB (+6,965 MB), Power Query 7,006 MB vs 190 MB, model 100 MB vs 73 MB.
- Model size in memory when the full refresh started: 134 MB. The refresh may use the SKU maximum minus this: 25,466 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,932 MB: OVER (250%); F16 4,986 MB: OVER (147%); F32 10,106 MB: fits (73%); F64 25,466 MB: fits (29%); PPU 102,266 MB: fits (7%); F2-csv 2,932 MB: OVER (250%); F2-sql 2,932 MB: OVER (250%); F64-NE 25,466 MB: fits (29%); F64-NE-csv 25,466 MB: fits (29%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        501.8     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        487.6    18.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        273.9    18.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        273.6    17.9 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        213.7     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.8     1.6       0
                                                  Sales.Sales Line Label       TabularRefresh          5.2     5.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.0     6.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.8     4.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.7     1.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          3.6     1.5  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.5     0.6       0
```

## Log

```
2026-11-20T20:19:09Z run 20261120T201832Z-v99o-5a05: variant=v99o-sorts data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T20:19:17Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T20:19:19Z F64-NE-csv: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T20:19:19Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T20:19:37Z F64-NE-csv: model size in memory before the refresh: 133.8 MB
2026-11-20T20:19:37Z F64-NE-csv: refresh started, request 85096721-5a9f-49a7-b455-00db3e9d32bb
2026-11-20T20:28:18Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T20:28:19Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T20:29:54Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T20:29:57Z F64-NE-csv: model size in memory right after the refresh: 133.8 MB
```
