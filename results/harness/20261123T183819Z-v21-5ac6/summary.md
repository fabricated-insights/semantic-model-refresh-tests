# Harness run 20261123T183819Z-v21-5ac6

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 1c40b982-7d97-41aa-ab7b-cdcf142eb10b
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,456 MB, Power Query 3,274 MB, duration 1 min, CPU 101 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request fdfbf8b0-c1ee-476a-a3e0-7d6f414363b8, 2026-11-23T18:40:59.86 to 2026-11-23T18:41:47.317, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64 data-1m-v1: refreshed, peak 3,499 MB (2026-11-23T13:57:54Z).
  - Peak change: -43 MB (-1.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 3,456 MB vs 667 MB (+2,789 MB), Power Query 3,274 MB vs 592 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (117%); F16 5,001 MB: fits (69%); F32 10,121 MB: fits (34%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (117%); F2-sql 2,947 MB: OVER (117%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72 TabularSequencePoint         42.5     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh         41.4     1.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         35.7    11.7       0
                         Customer Stats.Customer Stats           ExecuteSql         35.6     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         34.6    11.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         34.3    11.6 2349091
                         Customer Stats.Customer Stats              Process          5.8     1.3       0
                         Customer Stats.Customer Stats             ReadData          5.5     1.1  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.2     5.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.1     5.1       0
                                                                     Commit          2.9     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.5     0.9       0
```

## Log

```
2026-11-23T18:40:24Z run 20261123T183819Z-v21-5ac6: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T18:40:33Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T18:40:35Z F64: v21-pq-group-by is 215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T18:40:59Z F64: model size in memory before the refresh: 118.6 MB
2026-11-23T18:41:00Z F64: refresh started, request fdfbf8b0-c1ee-476a-a3e0-7d6f414363b8
2026-11-23T18:42:10Z F64: refresh refreshed (Completed) 
2026-11-23T18:42:10Z F64: monitoring database Monitoring KQL database
2026-11-23T18:42:28Z F64: ExecutionMetrics event found
2026-11-23T18:43:34Z F64: model size in memory right after the refresh: 118.6 MB
```
