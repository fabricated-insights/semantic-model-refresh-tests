# Harness run 20261124T021842Z-v19b-5ac6

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: afbc69d0-4b07-4718-b429-59298d46ccc2
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 577 MB, Power Query 486 MB, duration 2 min, CPU 175 s, rows 2,561,255, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 118841e1-d363-4072-bd7b-f7abd9cbf650, 2026-11-24T02:21:31.473 to 2026-11-24T02:24:00.227, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v19b-rfm-only-1m on F64 data-1m-v1: refreshed, peak 470 MB (2026-11-23T21:51:56Z).
  - Peak change: +107 MB (+22.8%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 25,534 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (19%); F16 5,054 MB: fits (11%); F32 10,174 MB: fits (6%); F64 25,534 MB: fits (2%); PPU 102,334 MB: fits (1%); F2-csv 3,000 MB: fits (19%); F2-sql 3,000 MB: fits (19%); F64-NE 25,534 MB: fits (2%); F64-NE-csv 25,534 MB: fits (2%); F64-NE-api 25,534 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  109cfc79-c3fb-452d-bf8b-7e45c014985b TabularSequencePoint        141.0     0.1       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         73.0     0.1       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         72.9     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         59.4    20.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         58.6    20.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         58.0    20.2 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.1    12.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.9    10.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.6     1.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.4     1.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.3     1.7  104990
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59           ExecuteSql          2.0     0.0       0
```

## Log

```
2026-11-24T02:20:48Z run 20261124T021842Z-v19b-5ac6: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-24T02:21:01Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-24T02:21:06Z F64: v19b-rfm-only-1m is 109cfc79-c3fb-452d-bf8b-7e45c014985b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T02:21:31Z F64: model size in memory before the refresh: 66.2 MB
2026-11-24T02:21:31Z F64: refresh started, request 118841e1-d363-4072-bd7b-f7abd9cbf650
2026-11-24T02:24:12Z F64: refresh refreshed (Completed) 
2026-11-24T02:24:12Z F64: monitoring database Monitoring KQL database
2026-11-24T02:26:49Z F64: ExecutionMetrics event found
2026-11-24T02:26:51Z F64: model size in memory right after the refresh: 93.7 MB
```
