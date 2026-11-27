# Harness run 20261123T131226Z-v20-5ac6

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 09ce412b-0e99-4830-ad08-d07732373528
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 5,313 MB, Power Query 5,128 MB, duration 2 min, CPU 122 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 06178b75-c922-4777-a303-d830319b517f, 2026-11-23T13:16:36.97 to 2026-11-23T13:18:29.837, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v20-pq-sort on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (177%); F16 5,055 MB: OVER (105%); F32 10,175 MB: fits (52%); F64 25,535 MB: fits (21%); PPU 102,335 MB: fits (5%); F2-csv 3,001 MB: OVER (177%); F2-sql 3,001 MB: OVER (177%); F64-NE 25,535 MB: fits (21%); F64-NE-csv 25,535 MB: fits (21%); F64-NE-api 25,535 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  d6f42335-d4fb-411e-9ca5-a063e204bb89 TabularSequencePoint        107.0     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        100.7    12.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         52.9    12.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         52.7    11.9 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         47.8     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.7     5.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.6     4.5       0
                                                                     Commit          2.8     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.6     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.2     0.8  104990
      Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          0.8     0.0       0
```

## Log

```
2026-11-23T13:15:48Z run 20261123T131226Z-v20-5ac6: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T13:15:59Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T13:16:00Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T13:16:36Z F64: model size in memory before the refresh: 65.3 MB
2026-11-23T13:16:37Z F64: refresh started, request 06178b75-c922-4777-a303-d830319b517f
2026-11-23T13:18:47Z F64: refresh refreshed (Completed) 
2026-11-23T13:18:48Z F64: monitoring database Monitoring KQL database
2026-11-23T13:20:24Z F64: ExecutionMetrics event found
2026-11-23T13:20:27Z F64: model size in memory right after the refresh: 91.9 MB
```
