# Harness run 20261123T225048Z-v21-5ac6

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 489fd72b-8990-4821-93d2-f591e75dcf45
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 3,443 MB, Power Query 3,258 MB, duration 1 min, CPU 102 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request 20c63112-051b-40ee-840e-7710c6170de2, 2026-11-23T22:53:36.84 to 2026-11-23T22:54:26.293, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64 data-1m-v1: refreshed, peak 3,456 MB (2026-11-23T18:43:33Z).
  - Peak change: -13 MB (-0.4%).
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 3,443 MB vs 667 MB (+2,776 MB), Power Query 3,258 MB vs 592 MB, model 85 MB vs 73 MB.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (117%); F16 5,001 MB: fits (69%); F32 10,121 MB: fits (34%); F64 25,481 MB: fits (14%); PPU 102,281 MB: fits (3%); F2-csv 2,947 MB: OVER (117%); F2-sql 2,947 MB: OVER (117%); F64-NE 25,481 MB: fits (14%); F64-NE-csv 25,481 MB: fits (14%); F64-NE-api 25,481 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72 TabularSequencePoint         43.1     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh         42.2     1.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         36.2    12.1       0
                         Customer Stats.Customer Stats           ExecuteSql         36.0     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         35.1    12.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         34.9    12.0 2349091
                         Customer Stats.Customer Stats              Process          6.1     1.3       0
                         Customer Stats.Customer Stats             ReadData          5.8     1.1  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          3.6     4.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          3.5     3.6       0
                                                                     Commit          3.1     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.5     1.0       0
```

## Log

```
2026-11-23T22:53:02Z run 20261123T225048Z-v21-5ac6: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T22:53:10Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T22:53:11Z F64: v21-pq-group-by is 215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T22:53:36Z F64: model size in memory before the refresh: 118.6 MB
2026-11-23T22:53:37Z F64: refresh started, request 20c63112-051b-40ee-840e-7710c6170de2
2026-11-23T22:54:47Z F64: refresh refreshed (Completed) 
2026-11-23T22:54:47Z F64: monitoring database Monitoring KQL database
2026-11-23T22:56:22Z F64: ExecutionMetrics event found
2026-11-23T22:56:25Z F64: model size in memory right after the refresh: 118.6 MB
```
