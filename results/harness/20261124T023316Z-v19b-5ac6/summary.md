# Harness run 20261124T023316Z-v19b-5ac6

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: d5197f42-8120-46e4-be98-0e9e3acd590c
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 1,029 MB, Power Query 749 MB, duration 1 min, CPU 188 s, rows 2,561,255, model 73 MB (Backup step in SemanticModelLogs)
- Refresh request 46f6a3b7-f7fc-4ce3-a98c-f598e72fa5f1, 2026-11-24T02:36:31.45 to 2026-11-24T02:38:00.64, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v19b-rfm-only-1m on F64 data-1m-v1: refreshed, peak 826 MB (2026-11-23T22:01:51Z).
  - Peak change: +203 MB (+24.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 1,029 MB vs 667 MB (+362 MB), Power Query 749 MB vs 592 MB, model 73 MB vs 73 MB.
- Model size in memory when the full refresh started: 94 MB. The refresh may use the SKU maximum minus this: 25,506 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,972 MB: fits (35%); F16 5,026 MB: fits (20%); F32 10,146 MB: fits (10%); F64 25,506 MB: fits (4%); PPU 102,306 MB: fits (1%); F2-csv 2,972 MB: fits (35%); F2-sql 2,972 MB: fits (35%); F64-NE 25,506 MB: fits (4%); F64-NE-csv 25,506 MB: fits (4%); F64-NE-api 25,506 MB: fits (4%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  109cfc79-c3fb-452d-bf8b-7e45c014985b TabularSequencePoint         79.6     0.1       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         79.4     0.0       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         79.1     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         62.6    20.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         61.9    20.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         61.3    20.2 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.3    12.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.2    11.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.8     2.1       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          3.3     2.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          3.2     2.0  104990
        Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          2.4     0.1       0
```

## Log

```
2026-11-24T02:35:53Z run 20261124T023316Z-v19b-5ac6: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-24T02:36:02Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-24T02:36:04Z F64: v19b-rfm-only-1m is 109cfc79-c3fb-452d-bf8b-7e45c014985b, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T02:36:31Z F64: model size in memory before the refresh: 93.7 MB
2026-11-24T02:36:31Z F64: refresh started, request 46f6a3b7-f7fc-4ce3-a98c-f598e72fa5f1
2026-11-24T02:38:12Z F64: refresh refreshed (Completed) 
2026-11-24T02:38:12Z F64: monitoring database Monitoring KQL database
2026-11-24T02:40:48Z F64: ExecutionMetrics event found
2026-11-24T02:40:50Z F64: model size in memory right after the refresh: 93.7 MB
```
