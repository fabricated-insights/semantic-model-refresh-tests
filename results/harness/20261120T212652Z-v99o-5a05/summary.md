# Harness run 20261120T212652Z-v99o-5a05

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 718362d7-64a8-43b2-a108-81da401ce9bd
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 7,344 MB, Power Query 7,003 MB, duration 8 min, CPU 627 s, rows 21,583,972, model 100 MB (Backup step in SemanticModelLogs)
- Refresh request 1347182a-8fe0-4db3-a057-4b19a8a72244, 2026-11-20T21:30:10.09 to 2026-11-20T21:38:34.937, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99o-sorts on F64-NE-csv data-1m-v1: refreshed, peak 7,338 MB (2026-11-20T20:29:55Z).
  - Peak change: +6 MB (+0.1%).
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T20:45:40Z): peak 7,344 MB vs 376 MB (+6,968 MB), Power Query 7,003 MB vs 193 MB, model 100 MB vs 73 MB.
- Model size in memory when the full refresh started: 134 MB. The refresh may use the SKU maximum minus this: 25,466 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,932 MB: OVER (250%); F16 4,986 MB: OVER (147%); F32 10,106 MB: fits (73%); F64 25,466 MB: fits (29%); PPU 102,266 MB: fits (7%); F2-csv 2,932 MB: OVER (250%); F2-sql 2,932 MB: OVER (250%); F64-NE 25,466 MB: fits (29%); F64-NE-csv 25,466 MB: fits (29%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        496.0     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        481.4    18.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        267.0    18.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        266.7    18.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        214.4     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.5     1.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.6     6.5       0
                                                  Sales.Sales Line Label       TabularRefresh          4.6     4.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.3     4.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.8     1.4       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          3.7     1.4  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.0     0.6       0
```

## Log

```
2026-11-20T21:29:29Z run 20261120T212652Z-v99o-5a05: variant=v99o-sorts data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T21:29:40Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T21:29:42Z F64-NE-csv: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T21:29:42Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T21:30:09Z F64-NE-csv: model size in memory before the refresh: 133.8 MB
2026-11-20T21:30:10Z F64-NE-csv: refresh started, request 1347182a-8fe0-4db3-a057-4b19a8a72244
2026-11-20T21:38:51Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T21:38:52Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T21:40:28Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T21:40:31Z F64-NE-csv: model size in memory right after the refresh: 133.8 MB
```
