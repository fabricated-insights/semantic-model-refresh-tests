# Harness run 20261123T155136Z-v99i-5ac6

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 59b04268-0830-4360-9bbd-873514e0bc35
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 24,175 MB, Power Query 23,707 MB, duration 44 min, CPU 7,412 s, rows 38,422,496, model 534 MB (Backup step in SemanticModelLogs)
- Refresh request 4d9428db-0887-49c0-ae1e-01c1478290c9, 2026-11-23T15:54:35.103 to 2026-11-23T16:38:43.053, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99i-buffer-stg-sales on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 24,939 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (1005%); F16 4,459 MB: OVER (542%); F32 9,579 MB: OVER (252%); F64 24,939 MB: fits (97%); PPU 101,739 MB: fits (24%); F2-csv 2,405 MB: OVER (1005%); F2-sql 2,405 MB: OVER (1005%); F64-NE 24,939 MB: fits (97%); F64-NE-csv 24,939 MB: fits (97%); F64-NE-api 24,939 MB: fits (97%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056 TabularSequencePoint       2632.8     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       2011.9    83.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1901.0    26.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1312.4    26.7       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1312.1    26.7 2349091
                           Sales Flat.Sales Flat              Process       1164.5    82.9       0
                           Sales Flat.Sales Flat             ReadData       1163.9    82.9 2349091
                           Sales Flat.Sales Flat           ExecuteSql        847.3     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        588.6     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        552.4     2.6       0
                   Customer Stats.Customer Stats           ExecuteSql        360.0     0.0       0
                   Customer Stats.Customer Stats              Process        192.3     2.5       0
```

## Log

```
2026-11-23T15:53:51Z run 20261123T155136Z-v99i-5ac6: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T15:54:07Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T15:54:09Z F64: v99i-buffer-stg-sales is fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T15:54:34Z F64: model size in memory before the refresh: 660.7 MB
2026-11-23T15:54:35Z F64: refresh started, request 4d9428db-0887-49c0-ae1e-01c1478290c9
2026-11-23T16:38:54Z F64: refresh refreshed (Completed) 
2026-11-23T16:38:54Z F64: monitoring database Monitoring KQL database
2026-11-23T16:40:30Z F64: ExecutionMetrics event found
2026-11-23T16:40:34Z F64: model size in memory right after the refresh: 660.7 MB
```
