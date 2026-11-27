# Harness run 20261123T132103Z-v20-5ac6

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 16307396-e481-49d9-9ff4-c24a53605847
- Refresh parallelism requested: 2

## F64

- Result: **refreshed** 
- Peak 5,292 MB, Power Query 5,070 MB, duration 2 min, CPU 121 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 60727096-80eb-4b2a-9797-463f3c48c39a, 2026-11-23T13:25:07.253 to 2026-11-23T13:26:54.907, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v20-pq-sort on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (178%); F16 5,028 MB: OVER (105%); F32 10,148 MB: fits (52%); F64 25,508 MB: fits (21%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (178%); F2-sql 2,974 MB: OVER (178%); F64-NE 25,508 MB: fits (21%); F64-NE-csv 25,508 MB: fits (21%); F64-NE-api 25,508 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    d6f42335-d4fb-411e-9ca5-a063e204bb89 TabularSequencePoint        102.4     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         99.8    10.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         52.5    10.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         52.3    10.7 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         47.3     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          4.3     5.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          4.1     4.1       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.3     0.8       0
                                                                                       Commit          2.2     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          1.4     0.7       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.3     0.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          1.3     0.7  104990
```

## Log

```
2026-11-23T13:23:57Z run 20261123T132103Z-v20-5ac6: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T13:24:26Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T13:24:28Z F64: v20-pq-sort is d6f42335-d4fb-411e-9ca5-a063e204bb89, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T13:25:07Z F64: model size in memory before the refresh: 91.9 MB
2026-11-23T13:25:07Z F64: refresh started, request 60727096-80eb-4b2a-9797-463f3c48c39a
2026-11-23T13:27:18Z F64: refresh refreshed (Completed) 
2026-11-23T13:27:18Z F64: monitoring database Monitoring KQL database
2026-11-23T13:29:56Z F64: ExecutionMetrics event found
2026-11-23T13:29:58Z F64: model size in memory right after the refresh: 91.9 MB
```
