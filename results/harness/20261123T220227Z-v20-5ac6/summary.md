# Harness run 20261123T220227Z-v20-5ac6

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 13497d40-c736-4117-a00d-f37eb7d6dd20
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 5,092 MB, Power Query 4,906 MB, duration 11 min, CPU 1,013 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 41d08056-10e7-4e38-8417-4e842a767c6e, 2026-11-23T22:06:25.923 to 2026-11-23T22:17:49.843, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64 data-1m-v1: refreshed, peak 5,066 MB (2026-11-23T17:59:33Z).
  - Peak change: +26 MB (+0.5%).
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (170%); F16 5,055 MB: OVER (101%); F32 10,175 MB: fits (50%); F64 25,535 MB: fits (20%); PPU 102,335 MB: fits (5%); F2-csv 3,001 MB: OVER (170%); F2-sql 3,001 MB: OVER (170%); F64-NE 25,535 MB: fits (20%); F64-NE-csv 25,535 MB: fits (20%); F64-NE-api 25,535 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  d6f42335-d4fb-411e-9ca5-a063e204bb89 TabularSequencePoint        675.4     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        663.6    23.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        500.2    23.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        499.7    23.3 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        163.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.4    10.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.2     9.2       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.2     2.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.7     1.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.6     1.8  104990
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          1.8     0.1       0
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc           ExecuteSql          1.7     0.0       0
```

## Log

```
2026-11-23T22:05:44Z run 20261123T220227Z-v20-5ac6: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T22:05:53Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T22:05:57Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T22:06:25Z F64: model size in memory before the refresh: 65.3 MB
2026-11-23T22:06:26Z F64: refresh started, request 41d08056-10e7-4e38-8417-4e842a767c6e
2026-11-23T22:18:08Z F64: refresh refreshed (Completed) 
2026-11-23T22:18:08Z F64: monitoring database Monitoring KQL database
2026-11-23T22:19:43Z F64: ExecutionMetrics event found
2026-11-23T22:20:35Z F64: model size in memory right after the refresh: 91.9 MB
```
