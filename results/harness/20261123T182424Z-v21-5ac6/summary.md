# Harness run 20261123T182424Z-v21-5ac6

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 8afd3d0a-408d-4664-8a30-362e2c8a4aed
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 3,411 MB, Power Query 3,290 MB, duration 1 min, CPU 92 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 7d743b1a-612e-4283-9fa8-73df356706d8, 2026-11-23T18:27:21.493 to 2026-11-23T18:28:43.41, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64 data-1m-v1: refreshed, peak 3,483 MB (2026-11-23T13:45:06Z).
  - Peak change: -72 MB (-2.1%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (115%); F16 5,028 MB: fits (68%); F32 10,148 MB: fits (34%); F64 25,508 MB: fits (13%); PPU 102,308 MB: fits (3%); F2-csv 2,974 MB: OVER (115%); F2-sql 2,974 MB: OVER (115%); F64-NE 25,508 MB: fits (13%); F64-NE-csv 25,508 MB: fits (13%); F64-NE-api 25,508 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72 TabularSequencePoint         75.4     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh         37.0     1.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         32.7    10.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         32.3    10.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         32.1    10.7 2349091
                         Customer Stats.Customer Stats           ExecuteSql         30.7     0.0       0
                         Customer Stats.Customer Stats              Process          5.8     1.4       0
                         Customer Stats.Customer Stats             ReadData          5.5     1.2  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.7     5.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.6     4.6       0
                                                                     Commit          2.9     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.6     0.9       0
```

## Log

```
2026-11-23T18:26:39Z run 20261123T182424Z-v21-5ac6: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T18:26:51Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T18:26:54Z F64: v21-pq-group-by is 215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T18:27:21Z F64: model size in memory before the refresh: 92.1 MB
2026-11-23T18:27:21Z F64: refresh started, request 7d743b1a-612e-4283-9fa8-73df356706d8
2026-11-23T18:29:02Z F64: refresh refreshed (Completed) 
2026-11-23T18:29:02Z F64: monitoring database Monitoring KQL database
2026-11-23T18:29:51Z F64: ExecutionMetrics event found
2026-11-23T18:30:29Z F64: model size in memory right after the refresh: 118.6 MB
```
