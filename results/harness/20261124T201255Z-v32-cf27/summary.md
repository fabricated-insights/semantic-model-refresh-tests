# Harness run 20261124T201255Z-v32-cf27

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 1ab0166c-92c7-47f0-a39e-661a87e24972
- Refresh parallelism requested: 1

## F64

- Result: **refreshed** 
- Peak 787 MB, Power Query 432 MB, duration 1 min, CPU 109 s, rows 24,570,331, model 221 MB (Backup step in SemanticModelLogs)
- Refresh request 8ae876ed-b528-4bae-bc4d-55b5875c1ec9, 2026-11-24T20:16:36.423 to 2026-11-24T20:18:11.467, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v32-calc-columns-aggregate on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 2,996 MB. The refresh may use the SKU maximum minus this: 22,604 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 70 MB: OVER (1128%); F16 2,124 MB: fits (37%); F32 7,244 MB: fits (11%); F64 22,604 MB: fits (3%); PPU 99,404 MB: fits (1%); F2-csv 70 MB: OVER (1128%); F2-sql 70 MB: OVER (1128%); F64-NE 22,604 MB: fits (3%); F64-NE-csv 22,604 MB: fits (3%); F64-NE-api 22,604 MB: fits (3%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  5c599620-07a4-4f5a-9f50-07e7127ad6ba TabularSequencePoint         78.0     0.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         53.0    21.4       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         52.2    21.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         52.0    21.3 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.0     7.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.8     5.8       0
                          Sales.Line Share Of Customer       TabularRefresh          3.4     2.2       0
                             Sales.Line Share Of Order       TabularRefresh          2.6     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.5     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.2     1.7       0
                                     Sales.Order Total       TabularRefresh          2.2     1.5       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.1     1.6  104990
```

## Log

```
2026-11-24T20:15:25Z run 20261124T201255Z-v32-cf27: variant=v32-calc-columns-aggregate data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=cf27e5d0-504e-4ceb-a401-10af20dc0cc9
2026-11-24T20:15:34Z F64: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T20:16:05Z F64: v32-calc-columns-aggregate is 5c599620-07a4-4f5a-9f50-07e7127ad6ba, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T20:16:36Z F64: model size in memory before the refresh: 2996.2 MB
2026-11-24T20:16:36Z F64: refresh started, request 8ae876ed-b528-4bae-bc4d-55b5875c1ec9
2026-11-24T20:18:17Z F64: refresh refreshed (Completed) 
2026-11-24T20:18:17Z F64: monitoring database Monitoring KQL database
2026-11-24T20:19:52Z F64: ExecutionMetrics event found
2026-11-24T20:20:27Z F64: model size in memory right after the refresh: 367.9 MB
```
