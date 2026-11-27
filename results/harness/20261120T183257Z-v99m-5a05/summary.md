# Harness run 20261120T183257Z-v99m-5a05

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-csv
- Expected commit: {"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"}
- Notebook run: 0715d058-ba36-4f9e-a35c-300de51acc7a
- Refresh parallelism requested: 6

## F64-NE-csv

- Result: **refreshed** 
- Peak 453 MB, Power Query 184 MB, duration 2 min, CPU 183 s, rows 21,583,972, model 102 MB (Backup step in SemanticModelLogs)
- Refresh request 972dc2fb-51b8-42b8-8502-1edd64347c29, 2026-11-20T18:33:47.893 to 2026-11-20T18:36:13.3, workspace at 60121ef, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99m-baseline-pq on F64-NE-csv data-1m-v1.
- Against v00-baseline on F64-NE-csv data-1m-v1 (2026-11-20T18:32:14Z): peak 453 MB vs 609 MB (-156 MB), Power Query 184 MB vs 591 MB, model 102 MB vs 73 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64-NE-csv.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: fits (15%); F16 5,120 MB: fits (9%); F32 10,240 MB: fits (4%); F64 25,600 MB: fits (2%); PPU 102,400 MB: fits (0%); F2-csv 3,066 MB: fits (15%); F2-sql 3,066 MB: fits (15%); F64-NE 25,600 MB: fits (2%); F64-NE-csv 25,600 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  c5cddf29-d8c0-424e-9442-8d4ad307f466 TabularSequencePoint        136.6     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        128.6    20.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        119.8    20.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        119.4    20.7 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql          8.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.2     9.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.0     7.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          6.6     1.6       0
                                Sales.Sales Line Label       TabularRefresh          5.4     5.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          4.2     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          4.1     1.5  104990
  Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          4.0     0.1       0
```

## Log

```
2026-11-20T18:33:22Z run 20261120T183257Z-v99m-5a05: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=csv targets=['F64-NE-csv'] expected_commit={"main": "eb585e4bb20f00c4f5196dab488d2b31c10568a2", "csv-switch": "60121ef8ce044100413e9d5e6e09c655b7a4c229"} pipeline_run=5a05b04e-0d96-4832-8506-56cbf179c604
2026-11-20T18:33:29Z F64-NE-csv: workspace already at 60121ef8ce044100413e9d5e6e09c655b7a4c229
2026-11-20T18:33:30Z F64-NE-csv: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType csv
2026-11-20T18:33:32Z F64-NE-csv: data sources set up (GitHub anonymous)
2026-11-20T18:33:47Z F64-NE-csv: model size in memory before the refresh: 0.1 MB
2026-11-20T18:33:48Z F64-NE-csv: refresh started, request 972dc2fb-51b8-42b8-8502-1edd64347c29
2026-11-20T18:36:28Z F64-NE-csv: refresh refreshed (Completed) 
2026-11-20T18:36:28Z F64-NE-csv: monitoring database Monitoring KQL database
2026-11-20T18:38:04Z F64-NE-csv: ExecutionMetrics event found
2026-11-20T18:38:38Z F64-NE-csv: model size in memory right after the refresh: 136.1 MB
```
