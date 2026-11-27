# Harness run 20261123T222902Z-v20-5ac6

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 84450350-46ed-4495-9873-300697c0e3d6
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 5,142 MB, Power Query 4,935 MB, duration 4 min, CPU 283 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 72df3beb-4d16-42cc-bd4f-9d726b2c516d, 2026-11-23T22:30:17.693 to 2026-11-23T22:34:18.86, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64 data-1m-v1: refreshed, peak 5,202 MB (2026-11-23T18:23:24Z).
  - Peak change: -60 MB (-1.2%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 5,142 MB vs 667 MB (+4,475 MB), Power Query 4,935 MB vs 592 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (173%); F16 5,028 MB: OVER (102%); F32 10,148 MB: fits (51%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (173%); F2-sql 2,974 MB: OVER (173%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  d6f42335-d4fb-411e-9ca5-a063e204bb89 TabularSequencePoint        233.0     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        229.7    18.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        127.0    18.8       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        126.7    18.6 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        102.5     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          9.3    10.7       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          9.1     9.1       0
                                                                     Commit          4.8     0.0       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.5     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.5     1.6       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.4     1.6  104990
  Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh          2.1     0.1       0
```

## Log

```
2026-11-23T22:29:46Z run 20261123T222902Z-v20-5ac6: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T22:29:56Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T22:29:57Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T22:30:17Z F64: model size in memory before the refresh: 91.9 MB
2026-11-23T22:30:17Z F64: refresh started, request 72df3beb-4d16-42cc-bd4f-9d726b2c516d
2026-11-23T22:34:28Z F64: refresh refreshed (Completed) 
2026-11-23T22:34:29Z F64: monitoring database Monitoring KQL database
2026-11-23T22:36:04Z F64: ExecutionMetrics event found
2026-11-23T22:36:23Z F64: model size in memory right after the refresh: 91.9 MB
```
