# Harness run 20261123T133051Z-v20-5ac6

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: fd805db6-5d23-44ee-a1de-dde2fab12036
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 5,288 MB, Power Query 5,069 MB, duration 2 min, CPU 167 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 4d4e6c46-f885-4c4d-a3bc-d63f7fb9ca4a, 2026-11-23T13:33:39.937 to 2026-11-23T13:36:10.257, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64 data-1m-v1: refreshed, peak 5,176 MB (2026-11-20T11:50:22Z).
  - Peak change: +112 MB (+2.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 5,288 MB vs 667 MB (+4,621 MB), Power Query 5,069 MB vs 592 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (178%); F16 5,028 MB: OVER (105%); F32 10,148 MB: fits (52%); F64 25,508 MB: fits (21%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (178%); F2-sql 2,974 MB: OVER (178%); F64-NE 25,508 MB: fits (21%); F64-NE-csv 25,508 MB: fits (21%); F64-NE-api 25,508 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  d6f42335-d4fb-411e-9ca5-a063e204bb89 TabularSequencePoint        145.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        133.5    10.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         82.3    10.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         82.0    10.8 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         51.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.3     5.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.2     4.2       0
                                                                     Commit          2.3     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.2     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.2     0.7  104990
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          0.9     0.0       0
```

## Log

```
2026-11-23T13:33:04Z run 20261123T133051Z-v20-5ac6: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T13:33:13Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T13:33:14Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T13:33:39Z F64: model size in memory before the refresh: 91.9 MB
2026-11-23T13:33:40Z F64: refresh started, request 4d4e6c46-f885-4c4d-a3bc-d63f7fb9ca4a
2026-11-23T13:36:20Z F64: refresh refreshed (Completed) 
2026-11-23T13:36:21Z F64: monitoring database Monitoring KQL database
2026-11-23T13:38:58Z F64: ExecutionMetrics event found
2026-11-23T13:39:01Z F64: model size in memory right after the refresh: 91.9 MB
```
