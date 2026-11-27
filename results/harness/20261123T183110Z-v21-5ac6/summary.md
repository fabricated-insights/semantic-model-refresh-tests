# Harness run 20261123T183110Z-v21-5ac6

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 685b5a15-a49a-43aa-b15d-f76dde63a481
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 3,735 MB, Power Query 3,530 MB, duration 1 min, CPU 102 s, rows 3,032,622, model 85 MB (Backup step in SemanticModelLogs)
- Refresh request bee5bc93-ac69-41a3-9d00-007ca9c93588, 2026-11-23T18:34:09.393 to 2026-11-23T18:34:58.927, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v21-pq-group-by on F64 data-1m-v1: refreshed, peak 3,891 MB (2026-11-23T13:51:48Z).
  - Peak change: -156 MB (-4.0%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 119 MB. The refresh may use the SKU maximum minus this: 25,481 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,947 MB: OVER (127%); F16 5,001 MB: fits (75%); F32 10,121 MB: fits (37%); F64 25,481 MB: fits (15%); PPU 102,281 MB: fits (4%); F2-csv 2,947 MB: OVER (127%); F2-sql 2,947 MB: OVER (127%); F64-NE 25,481 MB: fits (15%); F64-NE-csv 25,481 MB: fits (15%); F64-NE-api 25,481 MB: fits (15%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72 TabularSequencePoint         43.5     0.0       0
                         Customer Stats.Customer Stats       TabularRefresh         40.7     1.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         37.7    12.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         36.5    12.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         36.2    12.1 2349091
                         Customer Stats.Customer Stats           ExecuteSql         34.7     0.0       0
                         Customer Stats.Customer Stats              Process          6.0     1.3       0
                         Customer Stats.Customer Stats             ReadData          5.7     1.1  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.2     5.9       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.2     5.2       0
                                                                     Commit          2.9     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          1.7     0.9       0
```

## Log

```
2026-11-23T18:33:35Z run 20261123T183110Z-v21-5ac6: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T18:33:44Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T18:33:45Z F64: v21-pq-group-by is 215d5bec-5f3c-4bbe-9ebf-b0ca5a0d0e72, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T18:34:09Z F64: model size in memory before the refresh: 118.6 MB
2026-11-23T18:34:09Z F64: refresh started, request bee5bc93-ac69-41a3-9d00-007ca9c93588
2026-11-23T18:35:20Z F64: refresh refreshed (Completed) 
2026-11-23T18:35:20Z F64: monitoring database Monitoring KQL database
2026-11-23T18:36:55Z F64: ExecutionMetrics event found
2026-11-23T18:37:29Z F64: model size in memory right after the refresh: 118.6 MB
```
