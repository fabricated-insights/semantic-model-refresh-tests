# Harness run 20261124T005003Z-v99i-5ac6

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 90eb6105-7f00-4e8b-94a5-9cb50e2c2084
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 24,176 MB, Power Query 23,835 MB, duration 36 min, CPU 6,544 s, rows 38,422,496, model 536 MB (Backup step in SemanticModelLogs)
- Refresh request a1821b8c-2565-4267-8f36-6f7a69fbbac5, 2026-11-24T00:53:03.08 to 2026-11-24T01:29:04.08, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on F64 data-1m-v1: refreshed, peak 24,174 MB (2026-11-23T21:00:56Z).
  - Peak change: +2 MB (+0.0%).
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 24,939 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (1005%); F16 4,459 MB: OVER (542%); F32 9,579 MB: OVER (252%); F64 24,939 MB: fits (97%); PPU 101,739 MB: fits (24%); F2-csv 2,405 MB: OVER (1005%); F2-sql 2,405 MB: OVER (1005%); F64-NE 24,939 MB: fits (97%); F64-NE-csv 24,939 MB: fits (97%); F64-NE-api 24,939 MB: fits (97%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056 TabularSequencePoint       2146.5     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1954.6    70.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1647.1    27.1       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1135.9    27.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1135.5    27.0 2349091
                           Sales Flat.Sales Flat              Process        998.4    70.3       0
                           Sales Flat.Sales Flat             ReadData        997.6    70.3 2349091
                           Sales Flat.Sales Flat           ExecuteSql        956.1     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        511.0     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        356.9     2.6       0
                   Customer Stats.Customer Stats           ExecuteSql        263.9     0.0       0
                   Customer Stats.Customer Stats              Process         92.9     2.5       0
```

## Log

```
2026-11-24T00:52:19Z run 20261124T005003Z-v99i-5ac6: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-24T00:52:35Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-24T00:52:38Z F64: v99i-buffer-stg-sales is fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T00:53:02Z F64: model size in memory before the refresh: 660.7 MB
2026-11-24T00:53:03Z F64: refresh started, request a1821b8c-2565-4267-8f36-6f7a69fbbac5
2026-11-24T01:29:19Z F64: refresh refreshed (Completed) 
2026-11-24T01:29:19Z F64: monitoring database Monitoring KQL database
2026-11-24T01:30:55Z F64: ExecutionMetrics event found
2026-11-24T01:30:59Z F64: model size in memory right after the refresh: 662.8 MB
```
