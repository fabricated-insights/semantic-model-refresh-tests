# Harness run 20261123T215814Z-v19b-5ac6

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 616ca984-b0c8-4003-a670-9847d69e2fe3
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 826 MB, Power Query 548 MB, duration 1 min, CPU 92 s, rows 2,561,255, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 3f7476a4-3506-497c-989a-0d76ed1566f0, 2026-11-23T21:59:29.907 to 2026-11-23T22:00:12.067, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v19b-rfm-only-1m on F64 data-1m-v1: refreshed, peak 866 MB (2026-11-23T17:49:45Z).
  - Peak change: -40 MB (-4.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 826 MB vs 667 MB (+159 MB), Power Query 548 MB vs 592 MB, model 73 MB vs 73 MB.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 25,506 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (28%); F16 5,026 MB: fits (16%); F32 10,146 MB: fits (8%); F64 25,506 MB: fits (3%); PPU 102,306 MB: fits (1%); F2-csv 2,972 MB: fits (28%); F2-sql 2,972 MB: fits (28%); F64-NE 25,506 MB: fits (3%); F64-NE-csv 25,506 MB: fits (3%); F64-NE-api 25,506 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  109cfc79-c3fb-452d-bf8b-7e45c014985b TabularSequencePoint         35.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         35.3    11.0       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         35.1     0.0       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         35.0     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         34.3    11.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         34.1    10.9 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.5     6.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.4     5.4       0
                                                                     Commit          2.3     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.3     0.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.4     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.3     0.8  104990
```

## Log

```
2026-11-23T21:59:01Z run 20261123T215814Z-v19b-5ac6: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T21:59:09Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T21:59:11Z F64: v19b-rfm-only-1m is 109cfc79-c3fb-452d-bf8b-7e45c014985b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T21:59:29Z F64: model size in memory before the refresh: 93.7 MB
2026-11-23T21:59:30Z F64: refresh started, request 3f7476a4-3506-497c-989a-0d76ed1566f0
2026-11-23T22:00:15Z F64: refresh refreshed (Completed) 
2026-11-23T22:00:15Z F64: monitoring database Monitoring KQL database
2026-11-23T22:01:50Z F64: ExecutionMetrics event found
2026-11-23T22:01:52Z F64: model size in memory right after the refresh: 93.7 MB
```
