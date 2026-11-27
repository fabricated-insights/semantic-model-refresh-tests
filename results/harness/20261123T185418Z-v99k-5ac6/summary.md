# Harness run 20261123T185418Z-v99k-5ac6

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 4c2e846b-c0bf-4478-a73e-1eaf1d0cd9d2
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 12,975 MB, Power Query 12,928 MB, duration 4 min, CPU 322 s, rows 22,085,043, model 185 MB (Backup step in SemanticModelLogs)
- Refresh request ae01fcd6-0a98-4104-8743-3c6bbca8c985, 2026-11-23T18:57:45.66 to 2026-11-23T19:01:25.727, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99k-no-buffers on F64 data-1m-v1: refreshed, peak 14,220 MB (2026-11-23T14:24:45Z).
  - Peak change: -1,245 MB (-8.8%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 25,367 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (458%); F16 4,887 MB: OVER (265%); F32 10,007 MB: OVER (130%); F64 25,367 MB: fits (51%); PPU 102,167 MB: fits (13%); F2-csv 2,833 MB: OVER (458%); F2-sql 2,833 MB: OVER (458%); F64-NE 25,367 MB: fits (51%); F64-NE-csv 25,367 MB: fits (51%); F64-NE-api 25,367 MB: fits (51%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  15619243-80f2-4103-abfe-ed7d0d628749 TabularSequencePoint        211.8     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        202.1    12.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        119.7    12.6       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        119.6    12.6 2349091
                         Customer Stats.Customer Stats       TabularRefresh         84.5     1.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         82.4     0.0       0
                         Customer Stats.Customer Stats           ExecuteSql         61.8     0.0       0
                         Customer Stats.Customer Stats              Process         22.6     1.4       0
                         Customer Stats.Customer Stats             ReadData         22.3     1.2  471482
                                Sales.Sales Line Label       TabularRefresh          3.2     3.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.7     1.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          2.6     3.9       0
```

## Log

```
2026-11-23T18:56:57Z run 20261123T185418Z-v99k-5ac6: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T18:57:14Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T18:57:16Z F64: v99k-no-buffers is 15619243-80f2-4103-abfe-ed7d0d628749, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T18:57:45Z F64: model size in memory before the refresh: 232.6 MB
2026-11-23T18:57:45Z F64: refresh started, request ae01fcd6-0a98-4104-8743-3c6bbca8c985
2026-11-23T19:01:26Z F64: refresh refreshed (Completed) 
2026-11-23T19:01:26Z F64: monitoring database Monitoring KQL database
2026-11-23T19:03:02Z F64: ExecutionMetrics event found
2026-11-23T19:03:04Z F64: model size in memory right after the refresh: 232.6 MB
```
