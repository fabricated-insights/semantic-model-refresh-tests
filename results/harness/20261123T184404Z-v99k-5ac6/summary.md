# Harness run 20261123T184404Z-v99k-5ac6

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 76399e30-fdb9-4dea-9225-ad6caaa9b881
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 8,627 MB, Power Query 8,263 MB, duration 5 min, CPU 314 s, rows 22,085,043, model 185 MB (Backup step in SemanticModelLogs)
- Refresh request f380b7c9-7566-4339-9da2-43b1ffa68100, 2026-11-23T18:46:45.65 to 2026-11-23T18:51:51.957, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99k-no-buffers on F64 data-1m-v1: refreshed, peak 8,505 MB (2026-11-23T14:09:38Z).
  - Peak change: +122 MB (+1.4%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 198 MB. The refresh may use the SKU maximum minus this: 25,402 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,868 MB: OVER (301%); F16 4,922 MB: OVER (175%); F32 10,042 MB: fits (86%); F64 25,402 MB: fits (34%); PPU 102,202 MB: fits (8%); F2-csv 2,868 MB: OVER (301%); F2-sql 2,868 MB: OVER (301%); F64-NE 25,402 MB: fits (34%); F64-NE-csv 25,402 MB: fits (34%); F64-NE-api 25,402 MB: fits (34%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  15619243-80f2-4103-abfe-ed7d0d628749 TabularSequencePoint        297.2     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        198.4    12.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        120.3    12.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        120.2    12.7 2349091
                         Customer Stats.Customer Stats       TabularRefresh         81.1     1.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         78.1     0.0       0
                         Customer Stats.Customer Stats           ExecuteSql         56.7     0.0       0
                         Customer Stats.Customer Stats              Process         24.3     1.3       0
                         Customer Stats.Customer Stats             ReadData         24.0     1.1  471482
                                Sales.Sales Line Label       TabularRefresh          3.3     3.2       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.0     0.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          2.7     4.2       0
```

## Log

```
2026-11-23T18:46:08Z run 20261123T184404Z-v99k-5ac6: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T18:46:17Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T18:46:21Z F64: v99k-no-buffers is 15619243-80f2-4103-abfe-ed7d0d628749, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T18:46:45Z F64: model size in memory before the refresh: 197.8 MB
2026-11-23T18:46:45Z F64: refresh started, request f380b7c9-7566-4339-9da2-43b1ffa68100
2026-11-23T18:51:56Z F64: refresh refreshed (Completed) 
2026-11-23T18:51:57Z F64: monitoring database Monitoring KQL database
2026-11-23T18:53:32Z F64: ExecutionMetrics event found
2026-11-23T18:53:50Z F64: model size in memory right after the refresh: 232.6 MB
```
