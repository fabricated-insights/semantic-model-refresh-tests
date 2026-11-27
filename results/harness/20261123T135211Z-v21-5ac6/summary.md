# Harness run 20261123T135211Z-v21-5ac6

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: f8613f42-1ded-428d-a8b4-3880669dcbac
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,499 MB, Power Query 3,274 MB, duration 1 min, CPU 196 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request b8809505-b70f-4d51-9b8d-eb696492c66d, 2026-11-23T13:55:06.48 to 2026-11-23T13:56:39.33, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64 data-1m-v1: refreshed, peak 3,444 MB (2026-11-20T11:58:11Z).
  - Peak change: +55 MB (+1.6%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 3,499 MB vs 667 MB (+2,832 MB), Power Query 3,274 MB vs 592 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (119%); F16 5,001 MB: fits (70%); F32 10,121 MB: fits (35%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (119%); F2-sql 2,947 MB: OVER (119%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72 TabularSequencePoint         83.4     0.1       0
                                           Customer Stats.Customer Stats       TabularRefresh         81.7     2.5       0
                                           Customer Stats.Customer Stats           ExecuteSql         70.1     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         65.4    19.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         62.5    19.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         61.9    19.8 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.7    13.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         11.5    11.5       0
                                           Customer Stats.Customer Stats              Process         11.4     2.5       0
                                           Customer Stats.Customer Stats             ReadData         10.8     2.0  471482
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.3     1.9       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.5     0.6       0
```

## Log

```
2026-11-23T13:54:27Z run 20261123T135211Z-v21-5ac6: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T13:54:37Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T13:54:38Z F64: v21-pq-group-by is 215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T13:55:06Z F64: model size in memory before the refresh: 118.6 MB
2026-11-23T13:55:06Z F64: refresh started, request b8809505-b70f-4d51-9b8d-eb696492c66d
2026-11-23T13:56:47Z F64: refresh refreshed (Completed) 
2026-11-23T13:56:47Z F64: monitoring database Monitoring KQL database
2026-11-23T13:57:37Z F64: ExecutionMetrics event found
2026-11-23T13:57:55Z F64: model size in memory right after the refresh: 118.6 MB
```
