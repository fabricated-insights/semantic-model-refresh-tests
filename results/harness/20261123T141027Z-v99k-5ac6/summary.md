# Harness run 20261123T141027Z-v99k-5ac6

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: d2bcece6-e4df-41b2-99cc-32b18c67591d
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 14,220 MB, Power Query 14,099 MB, duration 9 min, CPU 1,002 s, rows 22,085,043, model 185 MB (Backup step in SemanticModelLogs)
- Refresh request a1be0ef6-be34-41ff-80de-b5cd4036d82b, 2026-11-23T14:13:24.767 to 2026-11-23T14:22:57.613, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99k-no-buffers on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 25,367 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (502%); F16 4,887 MB: OVER (291%); F32 10,007 MB: OVER (142%); F64 25,367 MB: fits (56%); PPU 102,167 MB: fits (14%); F2-csv 2,833 MB: OVER (502%); F2-sql 2,833 MB: OVER (502%); F64-NE 25,367 MB: fits (56%); F64-NE-csv 25,367 MB: fits (56%); F64-NE-api 25,367 MB: fits (56%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            15619243-80f2-4103-abfe-ed7d0d628749 TabularSequencePoint        564.8     0.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        551.7    13.8       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        375.4    13.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        375.3    13.7 2349091
                   Customer Stats.Customer Stats       TabularRefresh        203.3     1.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        176.1     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        133.1     0.0       0
                   Customer Stats.Customer Stats              Process         70.2     1.2       0
                   Customer Stats.Customer Stats             ReadData         69.9     1.0  471482
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          3.8     5.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          3.6     3.5       0
                          Sales.Sales Line Label       TabularRefresh          3.3     3.2       0
```

## Log

```
2026-11-23T14:12:42Z run 20261123T141027Z-v99k-5ac6: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T14:12:57Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T14:12:59Z F64: v99k-no-buffers is 15619243-80f2-4103-abfe-ed7d0d628749, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T14:13:24Z F64: model size in memory before the refresh: 232.6 MB
2026-11-23T14:13:24Z F64: refresh started, request a1be0ef6-be34-41ff-80de-b5cd4036d82b
2026-11-23T14:23:06Z F64: refresh refreshed (Completed) 
2026-11-23T14:23:07Z F64: monitoring database Monitoring KQL database
2026-11-23T14:24:44Z F64: ExecutionMetrics event found
2026-11-23T14:24:47Z F64: model size in memory right after the refresh: 232.6 MB
```
