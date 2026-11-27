# Harness run 20261123T135828Z-v99k-5ac6

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: e902a1e1-6909-4ce4-a576-371dfcb7c89d
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 8,505 MB, Power Query 8,174 MB, duration 6 min, CPU 386 s, rows 22,085,043, model 185 MB (Backup step in SemanticModelLogs)
- Refresh request 2224eb04-26da-4bdd-a715-d08f9a8d7c3f, 2026-11-23T14:01:48.277 to 2026-11-23T14:07:49.987, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99k-no-buffers on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 198 MB. The refresh may use the SKU maximum minus this: 25,402 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,868 MB: OVER (297%); F16 4,922 MB: OVER (173%); F32 10,042 MB: fits (85%); F64 25,402 MB: fits (33%); PPU 102,202 MB: fits (8%); F2-csv 2,868 MB: OVER (297%); F2-sql 2,868 MB: OVER (297%); F64-NE 25,402 MB: fits (33%); F64-NE-csv 25,402 MB: fits (33%); F64-NE-api 25,402 MB: fits (33%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            15619243-80f2-4103-abfe-ed7d0d628749 TabularSequencePoint        354.4     0.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        221.7    14.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        144.0    14.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        143.9    14.9 2349091
                   Customer Stats.Customer Stats       TabularRefresh        100.1     1.3       0
                   Customer Stats.Customer Stats           ExecuteSql         77.7     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         77.6     0.0       0
                   Customer Stats.Customer Stats              Process         22.4     1.3       0
                   Customer Stats.Customer Stats             ReadData         22.2     1.1  471482
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          3.6     5.3       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          3.4     3.4       0
                          Sales.Sales Line Label       TabularRefresh          3.3     3.2       0
```

## Log

```
2026-11-23T14:01:04Z run 20261123T135828Z-v99k-5ac6: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T14:01:14Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T14:01:19Z F64: v99k-no-buffers is 15619243-80f2-4103-abfe-ed7d0d628749, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T14:01:48Z F64: model size in memory before the refresh: 197.8 MB
2026-11-23T14:01:48Z F64: refresh started, request 2224eb04-26da-4bdd-a715-d08f9a8d7c3f
2026-11-23T14:08:00Z F64: refresh refreshed (Completed) 
2026-11-23T14:08:00Z F64: monitoring database Monitoring KQL database
2026-11-23T14:09:37Z F64: ExecutionMetrics event found
2026-11-23T14:09:40Z F64: model size in memory right after the refresh: 232.6 MB
```
