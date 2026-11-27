# Harness run 20261123T144104Z-v99i-5ac6

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 8435913c-1d8a-4453-a2af-076666440b97
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 13,471 MB, Power Query 13,151 MB, duration 66 min, CPU 6,064 s, rows 38,422,496, model 534 MB (Backup step in SemanticModelLogs)
- Refresh request 68b4b83a-9a61-45d5-a1fe-137ca15bdd3e, 2026-11-23T14:44:04.087 to 2026-11-23T15:50:03.543, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99i-buffer-stg-sales on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (439%); F16 5,120 MB: OVER (263%); F32 10,240 MB: OVER (132%); F64 25,600 MB: fits (53%); PPU 102,400 MB: fits (13%); F2-csv 3,066 MB: OVER (439%); F2-sql 3,066 MB: OVER (439%); F64-NE 25,600 MB: fits (53%); F64-NE-csv 25,600 MB: fits (53%); F64-NE-api 25,600 MB: fits (53%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056 TabularSequencePoint       3943.9     0.5       0
                           Sales Flat.Sales Flat       TabularRefresh       1866.3    69.9       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1394.4    24.5       0
                           Sales Flat.Sales Flat              Process       1154.7    69.8       0
                           Sales Flat.Sales Flat             ReadData       1153.9    69.8 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1152.8    24.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1152.5    24.4 2349091
                           Sales Flat.Sales Flat           ExecuteSql        711.6     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        320.7     2.3       0
                   Customer Stats.Customer Stats           ExecuteSql        276.0     0.0       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        241.5     0.0       0
                   Customer Stats.Customer Stats              Process         44.6     2.2       0
```

## Log

```
2026-11-23T14:43:20Z run 20261123T144104Z-v99i-5ac6: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T14:43:34Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T14:43:38Z F64: v99i-buffer-stg-sales is fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T14:44:03Z F64: model size in memory before the refresh: 0.4 MB
2026-11-23T14:44:04Z F64: refresh started, request 68b4b83a-9a61-45d5-a1fe-137ca15bdd3e
2026-11-23T15:50:29Z F64: refresh refreshed (Completed) 
2026-11-23T15:50:29Z F64: monitoring database Monitoring KQL database
2026-11-23T15:50:48Z F64: ExecutionMetrics event found
2026-11-23T15:50:51Z F64: model size in memory right after the refresh: 660.7 MB
```
