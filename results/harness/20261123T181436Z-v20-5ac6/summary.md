# Harness run 20261123T181436Z-v20-5ac6

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 894cb659-f00b-480e-87c7-9da60639853f
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 5,202 MB, Power Query 4,981 MB, duration 4 min, CPU 258 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 989ccf7a-a3ac-4985-a0f4-e3f09778cb2d, 2026-11-23T18:17:36.34 to 2026-11-23T18:21:26.063, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64 data-1m-v1: refreshed, peak 5,288 MB (2026-11-23T13:38:59Z).
  - Peak change: -86 MB (-1.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 5,202 MB vs 667 MB (+4,535 MB), Power Query 4,981 MB vs 592 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (175%); F16 5,028 MB: OVER (103%); F32 10,148 MB: fits (51%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (175%); F2-sql 2,974 MB: OVER (175%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    d6f42335-d4fb-411e-9ca5-a063e204bb89 TabularSequencePoint        222.9     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        220.3    19.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        111.6    19.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        111.2    19.7 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        108.6     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.7     8.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.5     7.5       0
                                                                                       Commit          4.7     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.8     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.9     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.8     1.7  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.5     0.6       0
```

## Log

```
2026-11-23T18:16:53Z run 20261123T181436Z-v20-5ac6: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T18:17:07Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T18:17:09Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T18:17:36Z F64: model size in memory before the refresh: 91.9 MB
2026-11-23T18:17:36Z F64: refresh started, request 989ccf7a-a3ac-4985-a0f4-e3f09778cb2d
2026-11-23T18:21:47Z F64: refresh refreshed (Completed) 
2026-11-23T18:21:47Z F64: monitoring database Monitoring KQL database
2026-11-23T18:23:23Z F64: ExecutionMetrics event found
2026-11-23T18:23:25Z F64: model size in memory right after the refresh: 91.9 MB
```
