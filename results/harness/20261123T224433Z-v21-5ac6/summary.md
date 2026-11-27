# Harness run 20261123T224433Z-v21-5ac6

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 9c26a5f2-71fd-41e6-b5c1-5955d4ddcf4f
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 3,886 MB, Power Query 3,642 MB, duration 1 min, CPU 99 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 2b232e71-1f88-45ec-8998-bf243611a17a, 2026-11-23T22:47:50.587 to 2026-11-23T22:48:36.863, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64 data-1m-v1: refreshed, peak 3,735 MB (2026-11-23T18:37:28Z).
  - Peak change: +151 MB (+4.0%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (132%); F16 5,001 MB: fits (78%); F32 10,121 MB: fits (38%); F64 25,481 MB: fits (15%); PPU 102,281 MB: fits (4%); F2-csv 2,947 MB: OVER (132%); F2-sql 2,947 MB: OVER (132%); F64-NE 25,481 MB: fits (15%); F64-NE-csv 25,481 MB: fits (15%); F64-NE-api 25,481 MB: fits (15%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72 TabularSequencePoint         40.4     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh         39.0     1.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         35.9    10.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         35.7    10.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         34.3    10.7 2349091
                         Customer Stats.Customer Stats           ExecuteSql         32.4     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.1     8.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.0     7.0       0
                         Customer Stats.Customer Stats              Process          6.6     1.2       0
                         Customer Stats.Customer Stats             ReadData          6.3     1.0  471482
                                                                     Commit          2.9     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.6     0.8       0
```

## Log

```
2026-11-23T22:47:11Z run 20261123T224433Z-v21-5ac6: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T22:47:21Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T22:47:22Z F64: v21-pq-group-by is 215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T22:47:50Z F64: model size in memory before the refresh: 118.6 MB
2026-11-23T22:47:50Z F64: refresh started, request 2b232e71-1f88-45ec-8998-bf243611a17a
2026-11-23T22:49:01Z F64: refresh refreshed (Completed) 
2026-11-23T22:49:01Z F64: monitoring database Monitoring KQL database
2026-11-23T22:49:50Z F64: ExecutionMetrics event found
2026-11-23T22:49:52Z F64: model size in memory right after the refresh: 118.6 MB
```
