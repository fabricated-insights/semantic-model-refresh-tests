# Harness run 20261123T201958Z-v99i-5ac6

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 971079bd-bf1f-4d4a-af33-4a688f614a98
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 24,174 MB, Power Query 23,743 MB, duration 37 min, CPU 6,752 s, rows 38,422,496, model 534 MB (Backup step in SemanticModelLogs)
- Refresh request 140aede6-7a56-4ff4-a1d3-8563c71a2c21, 2026-11-23T20:22:49.437 to 2026-11-23T20:59:36.443, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on F64 data-1m-v1: refreshed, peak 24,175 MB (2026-11-23T16:40:32Z).
  - Peak change: -1 MB (-0.0%).
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 24,937 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,403 MB: OVER (1006%); F16 4,457 MB: OVER (542%); F32 9,577 MB: OVER (252%); F64 24,937 MB: fits (97%); PPU 101,737 MB: fits (24%); F2-csv 2,403 MB: OVER (1006%); F2-sql 2,403 MB: OVER (1006%); F64-NE 24,937 MB: fits (97%); F64-NE-csv 24,937 MB: fits (97%); F64-NE-api 24,937 MB: fits (97%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056 TabularSequencePoint       2189.9     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1983.2    73.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1570.6    25.6       0
                           Sales Flat.Sales Flat              Process       1117.3    73.6       0
                           Sales Flat.Sales Flat             ReadData       1116.6    73.5 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1115.1    25.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1114.8    25.5 2349091
                           Sales Flat.Sales Flat           ExecuteSql        865.9     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        490.7     2.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        455.4     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        329.3     0.0       0
                   Customer Stats.Customer Stats              Process        161.3     2.4       0
```

## Log

```
2026-11-23T20:22:05Z run 20261123T201958Z-v99i-5ac6: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T20:22:19Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T20:22:21Z F64: v99i-buffer-stg-sales is fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T20:22:49Z F64: model size in memory before the refresh: 662.8 MB
2026-11-23T20:22:49Z F64: refresh started, request 140aede6-7a56-4ff4-a1d3-8563c71a2c21
2026-11-23T21:00:05Z F64: refresh refreshed (Completed) 
2026-11-23T21:00:05Z F64: monitoring database Monitoring KQL database
2026-11-23T21:00:55Z F64: ExecutionMetrics event found
2026-11-23T21:00:58Z F64: model size in memory right after the refresh: 660.7 MB
```
