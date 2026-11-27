# Harness run 20261123T191551Z-v99i-5ac6

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: a2b42337-6f86-480b-bd26-d98b225ed953
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 11,031 MB, Power Query 10,667 MB, duration 58 min, CPU 5,366 s, rows 38,422,496, model 536 MB (Backup step in SemanticModelLogs)
- Refresh request 6b3499e6-7a63-4db5-bbbf-ddc16b700926, 2026-11-23T19:19:19.447 to 2026-11-23T20:17:32.64, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on F64 data-1m-v1: refreshed, peak 13,471 MB (2026-11-23T15:50:49Z).
  - Peak change: -2,440 MB (-18.1%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 24,939 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (459%); F16 4,459 MB: OVER (247%); F32 9,579 MB: OVER (115%); F64 24,939 MB: fits (44%); PPU 101,739 MB: fits (11%); F2-csv 2,405 MB: OVER (459%); F2-sql 2,405 MB: OVER (459%); F64-NE 24,939 MB: fits (44%); F64-NE-csv 24,939 MB: fits (44%); F64-NE-api 24,939 MB: fits (44%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056 TabularSequencePoint       3479.2     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1518.8    69.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1391.6    25.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1008.9    25.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1008.7    25.6 2349091
                           Sales Flat.Sales Flat              Process        894.7    69.0       0
                           Sales Flat.Sales Flat             ReadData        894.0    68.9 2349091
                           Sales Flat.Sales Flat           ExecuteSql        624.1     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        435.0     2.3       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        382.6     0.0       0
                   Customer Stats.Customer Stats           ExecuteSql        287.8     0.0       0
                   Customer Stats.Customer Stats              Process        147.1     2.3       0
```

## Log

```
2026-11-23T19:18:36Z run 20261123T191551Z-v99i-5ac6: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T19:18:48Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T19:18:50Z F64: v99i-buffer-stg-sales is fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T19:19:19Z F64: model size in memory before the refresh: 660.7 MB
2026-11-23T19:19:19Z F64: refresh started, request 6b3499e6-7a63-4db5-bbbf-ddc16b700926
2026-11-23T20:17:39Z F64: refresh refreshed (Completed) 
2026-11-23T20:17:39Z F64: monitoring database Monitoring KQL database
2026-11-23T20:19:14Z F64: ExecutionMetrics event found
2026-11-23T20:19:17Z F64: model size in memory right after the refresh: 662.8 MB
```
