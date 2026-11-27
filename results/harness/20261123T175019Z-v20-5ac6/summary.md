# Harness run 20261123T175019Z-v20-5ac6

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 6d4f0862-72b1-4a16-80be-062dac2b2e7e
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 5,066 MB, Power Query 4,915 MB, duration 4 min, CPU 239 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 63565c7d-469b-4597-9f4c-f01a9defa7eb, 2026-11-23T17:53:14.113 to 2026-11-23T17:56:53.093, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64 data-1m-v1: refreshed, peak 5,313 MB (2026-11-23T13:20:26Z).
  - Peak change: -247 MB (-4.6%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (169%); F16 5,055 MB: OVER (100%); F32 10,175 MB: fits (50%); F64 25,535 MB: fits (20%); PPU 102,335 MB: fits (5%); F2-csv 3,001 MB: OVER (169%); F2-sql 3,001 MB: OVER (169%); F64-NE 25,535 MB: fits (20%); F64-NE-csv 25,535 MB: fits (20%); F64-NE-api 25,535 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  d6f42335-d4fb-411e-9ca5-a063e204bb89 TabularSequencePoint        211.7     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        202.8    19.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        104.6    19.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        104.2    19.3 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         98.0     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.4     8.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.3     7.3       0
                                                                     Commit          4.2     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.1     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.8     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.7     1.6  104990
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          0.9     1.8       0
```

## Log

```
2026-11-23T17:52:36Z run 20261123T175019Z-v20-5ac6: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T17:52:44Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T17:52:48Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T17:53:14Z F64: model size in memory before the refresh: 65.3 MB
2026-11-23T17:53:14Z F64: refresh started, request 63565c7d-469b-4597-9f4c-f01a9defa7eb
2026-11-23T17:56:55Z F64: refresh refreshed (Completed) 
2026-11-23T17:56:55Z F64: monitoring database Monitoring KQL database
2026-11-23T17:59:32Z F64: ExecutionMetrics event found
2026-11-23T17:59:34Z F64: model size in memory right after the refresh: 91.9 MB
```
