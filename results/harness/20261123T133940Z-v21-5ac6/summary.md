# Harness run 20261123T133940Z-v21-5ac6

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 7ab73439-d11c-4bad-83c6-6871067d58fa
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 3,483 MB, Power Query 3,325 MB, duration 3 min, CPU 188 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 0a79892b-184a-4414-be97-aaf9ed2aa9bd, 2026-11-23T13:40:48.163 to 2026-11-23T13:43:27.92, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v21-pq-group-by on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (117%); F16 5,028 MB: fits (69%); F32 10,148 MB: fits (34%); F64 25,508 MB: fits (14%); PPU 102,308 MB: fits (3%); F2-csv 2,974 MB: OVER (117%); F2-sql 2,974 MB: OVER (117%); F64-NE 25,508 MB: fits (14%); F64-NE-csv 25,508 MB: fits (14%); F64-NE-api 25,508 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72 TabularSequencePoint        150.4     0.1       0
                         Customer Stats.Customer Stats       TabularRefresh         77.3     2.5       0
                         Customer Stats.Customer Stats           ExecuteSql         64.9     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         63.3    21.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         62.3    21.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         61.7    21.2 2349091
                         Customer Stats.Customer Stats              Process         12.4     2.4       0
                         Customer Stats.Customer Stats             ReadData         11.8     2.0  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.5    12.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.4    11.4       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.7     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.5     1.6       0
```

## Log

```
2026-11-23T13:40:14Z run 20261123T133940Z-v21-5ac6: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T13:40:23Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T13:40:27Z F64: v21-pq-group-by is 215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T13:40:48Z F64: model size in memory before the refresh: 92.1 MB
2026-11-23T13:40:48Z F64: refresh started, request 0a79892b-184a-4414-be97-aaf9ed2aa9bd
2026-11-23T13:43:28Z F64: refresh refreshed (Completed) 
2026-11-23T13:43:29Z F64: monitoring database Monitoring KQL database
2026-11-23T13:45:05Z F64: ExecutionMetrics event found
2026-11-23T13:45:07Z F64: model size in memory right after the refresh: 118.6 MB
```
