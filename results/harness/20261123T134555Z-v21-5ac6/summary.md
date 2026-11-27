# Harness run 20261123T134555Z-v21-5ac6

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 5ed1966a-8555-42db-aba7-7271e185e9c5
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 3,891 MB, Power Query 3,620 MB, duration 1 min, CPU 187 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 1e6ce626-aee5-4511-8a63-0cec24aded83, 2026-11-23T13:49:00.243 to 2026-11-23T13:50:28.74, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v21-pq-group-by on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (132%); F16 5,001 MB: fits (78%); F32 10,121 MB: fits (38%); F64 25,481 MB: fits (15%); PPU 102,281 MB: fits (4%); F2-csv 2,947 MB: OVER (132%); F2-sql 2,947 MB: OVER (132%); F64-NE 25,481 MB: fits (15%); F64-NE-csv 25,481 MB: fits (15%); F64-NE-api 25,481 MB: fits (15%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72 TabularSequencePoint         78.2     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh         77.2     2.5       0
                         Customer Stats.Customer Stats           ExecuteSql         65.6     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         62.8    20.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         62.0    20.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         61.3    19.8 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.9    13.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.7    11.6       0
                         Customer Stats.Customer Stats              Process         11.4     2.5       0
                         Customer Stats.Customer Stats             ReadData         10.8     2.0  471482
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.6     1.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.7     1.8       0
```

## Log

```
2026-11-23T13:48:23Z run 20261123T134555Z-v21-5ac6: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T13:48:33Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T13:48:35Z F64: v21-pq-group-by is 215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T13:48:59Z F64: model size in memory before the refresh: 118.6 MB
2026-11-23T13:49:00Z F64: refresh started, request 1e6ce626-aee5-4511-8a63-0cec24aded83
2026-11-23T13:50:41Z F64: refresh refreshed (Completed) 
2026-11-23T13:50:41Z F64: monitoring database Monitoring KQL database
2026-11-23T13:51:31Z F64: ExecutionMetrics event found
2026-11-23T13:51:49Z F64: model size in memory right after the refresh: 118.6 MB
```
