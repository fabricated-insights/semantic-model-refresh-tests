# Harness run 20261120T191122Z-v99o-5a05

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 3e3d54fe-8bbf-41c7-b95e-e43817367018
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 7,340 MB, Power Query 6,994 MB, duration 8 min, CPU 578 s, rows 21,583,972, model 99 MB (Backup step in SemanticModelLogs)
- Refresh request f6a7ec46-29b5-4498-9e64-95777646e41d, 2026-11-20T19:14:15.987 to 2026-11-20T19:22:14.907, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99o-sorts on F64-NE-csv data-1m-v1.
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T18:32:14Z): peak 7,340 MB vs 609 MB (+6,731 MB), Power Query 6,994 MB vs 591 MB, model 99 MB vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (239%); F16 5,120 MB: OVER (143%); F32 10,240 MB: fits (72%); F64 25,600 MB: fits (29%); PPU 102,400 MB: fits (7%); F2-csv 3,066 MB: OVER (239%); F2-sql 3,066 MB: OVER (239%); F64-NE 25,600 MB: fits (29%); F64-NE-csv 25,600 MB: fits (29%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        471.6     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        461.9    19.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        295.3     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        166.5    19.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        166.2    18.9 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.8     6.5       0
                                Sales.Sales Line Label       TabularRefresh          4.8     4.5       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.7     1.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.6     4.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.0     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          3.8     1.5  104990
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          2.5     0.1       0
```

## Log

```
2026-11-20T19:13:37Z run 20261120T191122Z-v99o-5a05: variant=v99o-sorts data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T19:13:47Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T19:13:49Z F64-NE-csv: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T19:13:50Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T19:14:15Z F64-NE-csv: model size in memory before the refresh: 0.1 MB
2026-11-20T19:14:16Z F64-NE-csv: refresh started, request f6a7ec46-29b5-4498-9e64-95777646e41d
2026-11-20T19:22:27Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T19:22:27Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T19:24:03Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T19:24:05Z F64-NE-csv: model size in memory right after the refresh: 133.8 MB
```
