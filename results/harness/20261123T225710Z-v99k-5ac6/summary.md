# Harness run 20261123T225710Z-v99k-5ac6

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 328f20b3-638d-474d-9102-1c555c2ceae1
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 8,561 MB, Power Query 8,230 MB, duration 5 min, CPU 353 s, rows 22,085,043, model 185 MB (Backup step in SemanticModelLogs)
- Refresh request 48a5fb5b-a777-4341-b51c-5b3e06b5775b, 2026-11-23T22:58:32.653 to 2026-11-23T23:04:06.073, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99k-no-buffers on F64 data-1m-v1: refreshed, peak 8,627 MB (2026-11-23T18:53:49Z).
  - Peak change: -66 MB (-0.8%).
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 198 MB. The refresh may use the SKU maximum minus this: 25,402 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,868 MB: OVER (298%); F16 4,922 MB: OVER (174%); F32 10,042 MB: fits (85%); F64 25,402 MB: fits (34%); PPU 102,202 MB: fits (8%); F2-csv 2,868 MB: OVER (298%); F2-sql 2,868 MB: OVER (298%); F64-NE 25,402 MB: fits (34%); F64-NE-csv 25,402 MB: fits (34%); F64-NE-api 25,402 MB: fits (34%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            15619243-80f2-4103-abfe-ed7d0d628749 TabularSequencePoint        325.8     0.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        215.7    13.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        138.3    13.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        138.1    13.1 2349091
                   Customer Stats.Customer Stats       TabularRefresh         88.9     1.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         77.4     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql         66.8     0.0       0
                   Customer Stats.Customer Stats              Process         22.1     1.3       0
                   Customer Stats.Customer Stats             ReadData         21.8     1.1  471482
                          Sales.Sales Line Label       TabularRefresh          3.3     3.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          3.2     4.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          3.0     3.0       0
```

## Log

```
2026-11-23T22:57:59Z run 20261123T225710Z-v99k-5ac6: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T22:58:08Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T22:58:12Z F64: v99k-no-buffers is 15619243-80f2-4103-abfe-ed7d0d628749, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T22:58:32Z F64: model size in memory before the refresh: 197.8 MB
2026-11-23T22:58:32Z F64: refresh started, request 48a5fb5b-a777-4341-b51c-5b3e06b5775b
2026-11-23T23:04:13Z F64: refresh refreshed (Completed) 
2026-11-23T23:04:14Z F64: monitoring database Monitoring KQL database
2026-11-23T23:05:49Z F64: ExecutionMetrics event found
2026-11-23T23:05:51Z F64: model size in memory right after the refresh: 232.6 MB
```
