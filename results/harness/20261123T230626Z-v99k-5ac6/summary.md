# Harness run 20261123T230626Z-v99k-5ac6

- Task: refresh
- Variant: v99k-no-buffers
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 0d674425-5989-425e-89df-8b4f187c361d
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 13,188 MB, Power Query 13,120 MB, duration 14 min, CPU 1,472 s, rows 22,085,043, model 185 MB (Backup step in SemanticModelLogs)
- Refresh request ab7bbb8e-8f9f-44bd-96cc-6fce12accd54, 2026-11-23T23:07:30.673 to 2026-11-23T23:21:20.953, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99k-no-buffers on F64 data-1m-v1: refreshed, peak 12,975 MB (2026-11-23T19:03:03Z).
  - Peak change: +213 MB (+1.6%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 233 MB. The refresh may use the SKU maximum minus this: 25,367 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,833 MB: OVER (465%); F16 4,887 MB: OVER (270%); F32 10,007 MB: OVER (132%); F64 25,367 MB: fits (52%); PPU 102,167 MB: fits (13%); F2-csv 2,833 MB: OVER (465%); F2-sql 2,833 MB: OVER (465%); F64-NE 25,367 MB: fits (52%); F64-NE-csv 25,367 MB: fits (52%); F64-NE-api 25,367 MB: fits (52%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            15619243-80f2-4103-abfe-ed7d0d628749 TabularSequencePoint        818.6     0.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        804.3    12.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        538.7    12.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        538.6    12.5 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        265.6     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        217.9     1.4       0
                   Customer Stats.Customer Stats           ExecuteSql        141.7     0.0       0
                   Customer Stats.Customer Stats              Process         76.2     1.3       0
                   Customer Stats.Customer Stats             ReadData         75.9     1.1  471482
                          Sales.Sales Line Label       TabularRefresh          3.3     3.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          2.9     4.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          2.7     2.7       0
```

## Log

```
2026-11-23T23:07:01Z run 20261123T230626Z-v99k-5ac6: variant=v99k-no-buffers data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T23:07:10Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T23:07:12Z F64: v99k-no-buffers is 15619243-80f2-4103-abfe-ed7d0d628749, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T23:07:30Z F64: model size in memory before the refresh: 232.6 MB
2026-11-23T23:07:30Z F64: refresh started, request ab7bbb8e-8f9f-44bd-96cc-6fce12accd54
2026-11-23T23:21:43Z F64: refresh refreshed (Completed) 
2026-11-23T23:21:43Z F64: monitoring database Monitoring KQL database
2026-11-23T23:22:33Z F64: ExecutionMetrics event found
2026-11-23T23:22:36Z F64: model size in memory right after the refresh: 232.6 MB
```
