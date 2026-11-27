# Harness run 20261123T174622Z-v19b-5ac6

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: e8586835-8b75-49f8-9129-4fa2cf81f70d
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 866 MB, Power Query 676 MB, duration 1 min, CPU 95 s, rows 2,561,255, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 4b5fa674-8d31-4ebc-91b2-6bf7eb774919, 2026-11-23T17:47:22.82 to 2026-11-23T17:48:05.157, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v19b-rfm-only-1m on F64 data-1m-v1.
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 866 MB vs 667 MB (+199 MB), Power Query 676 MB vs 592 MB, model 73 MB vs 73 MB.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 25,506 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (29%); F16 5,026 MB: fits (17%); F32 10,146 MB: fits (9%); F64 25,506 MB: fits (3%); PPU 102,306 MB: fits (1%); F2-csv 2,972 MB: fits (29%); F2-sql 2,972 MB: fits (29%); F64-NE 25,506 MB: fits (3%); F64-NE-csv 25,506 MB: fits (3%); F64-NE-api 25,506 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  109cfc79-c3fb-452d-bf8b-7e45c014985b TabularSequencePoint         36.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         36.3    11.3       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         36.0     0.0       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         35.9     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         35.1    11.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         34.9    11.1 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.6     6.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.4     5.5       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.5     0.9       0
                                                                     Commit          2.4     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.6     0.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.5     0.8  104990
```

## Log

```
2026-11-23T17:46:54Z run 20261123T174622Z-v19b-5ac6: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T17:47:03Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T17:47:04Z F64: v19b-rfm-only-1m is 109cfc79-c3fb-452d-bf8b-7e45c014985b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T17:47:22Z F64: model size in memory before the refresh: 93.7 MB
2026-11-23T17:47:23Z F64: refresh started, request 4b5fa674-8d31-4ebc-91b2-6bf7eb774919
2026-11-23T17:48:08Z F64: refresh refreshed (Completed) 
2026-11-23T17:48:08Z F64: monitoring database Monitoring KQL database
2026-11-23T17:49:43Z F64: ExecutionMetrics event found
2026-11-23T17:49:46Z F64: model size in memory right after the refresh: 93.7 MB
```
