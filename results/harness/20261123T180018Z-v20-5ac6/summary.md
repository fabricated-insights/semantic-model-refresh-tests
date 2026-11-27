# Harness run 20261123T180018Z-v20-5ac6

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 8917a774-25b9-4fad-9868-63b96d42d95d
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 5,104 MB, Power Query 4,891 MB, duration 9 min, CPU 800 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request beaca993-c24a-47e4-844a-c54160787ceb, 2026-11-23T18:01:29.63 to 2026-11-23T18:10:42.077, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64 data-1m-v1: refreshed, peak 5,292 MB (2026-11-23T13:29:57Z).
  - Peak change: -188 MB (-3.6%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (172%); F16 5,028 MB: OVER (102%); F32 10,148 MB: fits (50%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (172%); F2-sql 2,974 MB: OVER (172%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    d6f42335-d4fb-411e-9ca5-a063e204bb89 TabularSequencePoint        545.4     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        528.0    20.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        424.9    20.5       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        424.6    20.3 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        102.9     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.3     9.4       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          8.1     8.0       0
                                                                                       Commit          4.3     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.3     1.6       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.7     1.5       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.6     1.5  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.2     0.6       0
```

## Log

```
2026-11-23T18:00:58Z run 20261123T180018Z-v20-5ac6: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T18:01:08Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T18:01:10Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T18:01:29Z F64: model size in memory before the refresh: 91.9 MB
2026-11-23T18:01:29Z F64: refresh started, request beaca993-c24a-47e4-844a-c54160787ceb
2026-11-23T18:11:11Z F64: refresh refreshed (Completed) 
2026-11-23T18:11:11Z F64: monitoring database Monitoring KQL database
2026-11-23T18:13:48Z F64: ExecutionMetrics event found
2026-11-23T18:13:51Z F64: model size in memory right after the refresh: 91.9 MB
```
