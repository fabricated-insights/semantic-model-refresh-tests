# Harness run 20261123T223645Z-v21-5ac6

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 919f3260-f378-40a8-bffd-93e81207cd89
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 3,379 MB, Power Query 3,285 MB, duration 1 min, CPU 100 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 1c6c5c01-a3c6-46ca-9746-503bf93245c0, 2026-11-23T22:40:46.067 to 2026-11-23T22:42:16.207, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64 data-1m-v1: refreshed, peak 3,411 MB (2026-11-23T18:30:28Z).
  - Peak change: -32 MB (-0.9%).
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (114%); F16 5,028 MB: fits (67%); F32 10,148 MB: fits (33%); F64 25,508 MB: fits (13%); PPU 102,308 MB: fits (3%); F2-csv 2,974 MB: OVER (114%); F2-sql 2,974 MB: OVER (114%); F64-NE 25,508 MB: fits (13%); F64-NE-csv 25,508 MB: fits (13%); F64-NE-api 25,508 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72 TabularSequencePoint         83.4     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh         43.7     1.3       0
                         Customer Stats.Customer Stats           ExecuteSql         37.6     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         33.5    10.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         33.2    10.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         33.0    10.7 2349091
                         Customer Stats.Customer Stats              Process          6.1     1.3       0
                         Customer Stats.Customer Stats             ReadData          5.8     1.1  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.5     5.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.4     4.4       0
                                                                     Commit          3.4     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.7     0.8       0
```

## Log

```
2026-11-23T22:40:01Z run 20261123T223645Z-v21-5ac6: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T22:40:15Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T22:40:18Z F64: v21-pq-group-by is 215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T22:40:45Z F64: model size in memory before the refresh: 92.1 MB
2026-11-23T22:40:46Z F64: refresh started, request 1c6c5c01-a3c6-46ca-9746-503bf93245c0
2026-11-23T22:42:26Z F64: refresh refreshed (Completed) 
2026-11-23T22:42:26Z F64: monitoring database Monitoring KQL database
2026-11-23T22:44:01Z F64: ExecutionMetrics event found
2026-11-23T22:44:03Z F64: model size in memory right after the refresh: 118.6 MB
```
