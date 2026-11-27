# Harness run 20261123T190335Z-v99k-5ac6

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 8f8709c2-ebc0-43dd-ad0e-975129aa3b57
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 13,015 MB, Power Query 12,939 MB, duration 9 min, CPU 877 s, rows 22,085,043, model 185 MB (Backup step in SemanticModelLogs)
- Refresh request ba0c2700-458f-4469-86cd-9e6e4f50805e, 2026-11-23T19:04:29.923 to 2026-11-23T19:13:42.283, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99k-no-buffers on F64 data-1m-v1: refreshed, peak 12,902 MB (2026-11-23T14:40:16Z).
  - Peak change: +113 MB (+0.9%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 13,015 MB vs 667 MB (+12,348 MB), Power Query 12,939 MB vs 592 MB, model 185 MB vs 73 MB.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 25,367 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (459%); F16 4,887 MB: OVER (266%); F32 10,007 MB: OVER (130%); F64 25,367 MB: fits (51%); PPU 102,167 MB: fits (13%); F2-csv 2,833 MB: OVER (459%); F2-sql 2,833 MB: OVER (459%); F64-NE 25,367 MB: fits (51%); F64-NE-csv 25,367 MB: fits (51%); F64-NE-api 25,367 MB: fits (51%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  15619243-80f2-4103-abfe-ed7d0d628749 TabularSequencePoint        542.8     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        532.7    13.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        395.9    13.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        395.8    13.7 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        136.6     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh         98.9     1.2       0
                         Customer Stats.Customer Stats           ExecuteSql         69.7     0.0       0
                         Customer Stats.Customer Stats              Process         29.1     1.2       0
                         Customer Stats.Customer Stats             ReadData         28.8     1.0  471482
                                Sales.Sales Line Label       TabularRefresh          3.4     3.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          3.3     4.3       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.3     0.9       0
```

## Log

```
2026-11-23T19:04:00Z run 20261123T190335Z-v99k-5ac6: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T19:04:10Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T19:04:11Z F64: v99k-no-buffers is 15619243-80f2-4103-abfe-ed7d0d628749, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T19:04:29Z F64: model size in memory before the refresh: 232.6 MB
2026-11-23T19:04:30Z F64: refresh started, request ba0c2700-458f-4469-86cd-9e6e4f50805e
2026-11-23T19:14:11Z F64: refresh refreshed (Completed) 
2026-11-23T19:14:11Z F64: monitoring database Monitoring KQL database
2026-11-23T19:15:01Z F64: ExecutionMetrics event found
2026-11-23T19:15:04Z F64: model size in memory right after the refresh: 232.6 MB
```
