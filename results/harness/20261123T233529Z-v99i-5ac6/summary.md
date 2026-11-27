# Harness run 20261123T233529Z-v99i-5ac6

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 21e21d9f-5c5d-4363-ab7b-f0337ee4f429
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 13,514 MB, Power Query 13,135 MB, duration 68 min, CPU 6,549 s, rows 38,422,496, model 534 MB (Backup step in SemanticModelLogs)
- Refresh request 00e11906-ea4f-4767-befe-83087a08c557, 2026-11-23T23:38:49.88 to 2026-11-24T00:47:32.413, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on F64 data-1m-v1: refreshed, peak 11,031 MB (2026-11-23T20:19:15Z).
  - Peak change: +2,483 MB (+22.5%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 24,939 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (562%); F16 4,459 MB: OVER (303%); F32 9,579 MB: OVER (141%); F64 24,939 MB: fits (54%); PPU 101,739 MB: fits (13%); F2-csv 2,405 MB: OVER (562%); F2-sql 2,405 MB: OVER (562%); F64-NE 24,939 MB: fits (54%); F64-NE-csv 24,939 MB: fits (54%); F64-NE-api 24,939 MB: fits (54%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056 TabularSequencePoint       4105.4     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1912.6    65.5       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1539.6    24.2       0
                           Sales Flat.Sales Flat              Process       1134.2    65.4       0
                           Sales Flat.Sales Flat             ReadData       1133.4    65.4 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1054.2    24.2       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1053.9    24.2 2349091
                           Sales Flat.Sales Flat           ExecuteSql        778.4     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        485.2     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        420.3     2.4       0
                   Customer Stats.Customer Stats           ExecuteSql        266.2     0.0       0
                   Customer Stats.Customer Stats              Process        154.0     2.3       0
```

## Log

```
2026-11-23T23:38:01Z run 20261123T233529Z-v99i-5ac6: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T23:38:16Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T23:38:18Z F64: v99i-buffer-stg-sales is fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T23:38:49Z F64: model size in memory before the refresh: 660.7 MB
2026-11-23T23:38:50Z F64: refresh started, request 00e11906-ea4f-4767-befe-83087a08c557
2026-11-24T00:47:42Z F64: refresh refreshed (Completed) 
2026-11-24T00:47:42Z F64: monitoring database Monitoring KQL database
2026-11-24T00:49:18Z F64: ExecutionMetrics event found
2026-11-24T00:49:22Z F64: model size in memory right after the refresh: 660.7 MB
```
