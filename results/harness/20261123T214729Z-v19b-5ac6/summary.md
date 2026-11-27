# Harness run 20261123T214729Z-v19b-5ac6

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: cce4ccc2-0f77-4a6b-bc4a-cc621a3ca4ff
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 470 MB, Power Query 333 MB, duration 1 min, CPU 87 s, rows 2,561,255, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request ae5c25cf-dc19-4c07-ba02-9e5b56470e5f, 2026-11-23T21:48:38.957 to 2026-11-23T21:49:54.087, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v19b-rfm-only-1m on F64 data-1m-v1: refreshed, peak 500 MB (2026-11-23T17:41:52Z).
  - Peak change: -30 MB (-6.0%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (16%); F16 5,054 MB: fits (9%); F32 10,174 MB: fits (5%); F64 25,534 MB: fits (2%); PPU 102,334 MB: fits (0%); F2-csv 3,000 MB: fits (16%); F2-sql 3,000 MB: fits (16%); F64-NE 25,534 MB: fits (2%); F64-NE-csv 25,534 MB: fits (2%); F64-NE-api 25,534 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  109cfc79-c3fb-452d-bf8b-7e45c014985b TabularSequencePoint         70.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         33.1    11.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         32.9    11.0       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         32.8     0.0       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         32.7     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         32.7    10.9 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.9     6.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.8     4.8       0
                                                                     Commit          2.4     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.5     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.3     0.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.2     0.8  104990
```

## Log

```
2026-11-23T21:48:03Z run 20261123T214729Z-v19b-5ac6: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T21:48:17Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T21:48:20Z F64: v19b-rfm-only-1m is 109cfc79-c3fb-452d-bf8b-7e45c014985b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T21:48:38Z F64: model size in memory before the refresh: 66.2 MB
2026-11-23T21:48:39Z F64: refresh started, request ae5c25cf-dc19-4c07-ba02-9e5b56470e5f
2026-11-23T21:50:19Z F64: refresh refreshed (Completed) 
2026-11-23T21:50:19Z F64: monitoring database Monitoring KQL database
2026-11-23T21:51:55Z F64: ExecutionMetrics event found
2026-11-23T21:51:57Z F64: model size in memory right after the refresh: 93.7 MB
```
