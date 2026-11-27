# Harness run 20261123T173723Z-v19b-5ac6

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: d93f0f48-7721-447a-9112-4e0d0b22e9d2
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 500 MB, Power Query 328 MB, duration 1 min, CPU 89 s, rows 2,561,255, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 9d269e33-47f7-40e8-9ea6-a48900f2b626, 2026-11-23T17:38:34.98 to 2026-11-23T17:39:52.657, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v19b-rfm-only-1m on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: fits (16%); F16 5,120 MB: fits (10%); F32 10,240 MB: fits (5%); F64 25,600 MB: fits (2%); PPU 102,400 MB: fits (0%); F2-csv 3,066 MB: fits (16%); F2-sql 3,066 MB: fits (16%); F64-NE 25,600 MB: fits (2%); F64-NE-csv 25,600 MB: fits (2%); F64-NE-api 25,600 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  109cfc79-c3fb-452d-bf8b-7e45c014985b TabularSequencePoint         73.2     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         34.8    10.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         34.6    10.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         34.4    10.8 2349091
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         34.1     0.0       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         33.9     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.0     6.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.9     4.9       0
                                                                     Commit          2.5     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.6     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.3     0.8  104990
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     0.8       0
```

## Log

```
2026-11-23T17:37:58Z run 20261123T173723Z-v19b-5ac6: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T17:38:13Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T17:38:17Z F64: v19b-rfm-only-1m is 109cfc79-c3fb-452d-bf8b-7e45c014985b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T17:38:34Z F64: model size in memory before the refresh: 0.0 MB
2026-11-23T17:38:35Z F64: refresh started, request 9d269e33-47f7-40e8-9ea6-a48900f2b626
2026-11-23T17:40:15Z F64: refresh refreshed (Completed) 
2026-11-23T17:40:15Z F64: monitoring database Monitoring KQL database
2026-11-23T17:41:50Z F64: ExecutionMetrics event found
2026-11-23T17:41:52Z F64: model size in memory right after the refresh: 93.7 MB
```
