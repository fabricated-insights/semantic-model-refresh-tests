# Harness run 20261122T125900Z-v20-4475

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: bd63e53c-47b0-4c58-afb5-3569d03b2770
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,191 MB, Power Query 4,926 MB, duration 3 min, CPU 217 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request 0f2d3e9c-93e3-432c-b506-d91625152072, 2026-11-22T13:01:35.887 to 2026-11-22T13:04:46.527, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64-NE-api data-1m-v1: refreshed, peak 5,098 MB (2026-11-22T12:58:32Z).
  - Peak change: +93 MB (+1.8%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 5,191 MB vs 1,704 MB (+3,487 MB), Power Query 4,926 MB vs 1,680 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 92 MB. The refresh may use the SKU maximum minus this: 25,508 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,974 MB: OVER (175%); F16 5,028 MB: OVER (103%); F32 10,148 MB: fits (51%); F64 25,508 MB: fits (20%); PPU 102,308 MB: fits (5%); F2-csv 2,974 MB: OVER (175%); F2-sql 2,974 MB: OVER (175%); F64-NE 25,508 MB: fits (20%); F64-NE-csv 25,508 MB: fits (20%); F64-NE-api 25,508 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        184.4     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        182.1    14.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql         97.5     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         84.3    14.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         84.1    14.6 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.1     7.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.9     5.9       0
                                                                                       Commit          3.6     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.0     1.3       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.1     1.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.0     1.2  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.7     0.5       0
```

## Log

```
2026-11-22T12:59:33Z run 20261122T125900Z-v20-4475: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T12:59:36Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T12:59:46Z F64-NE-api: updated v20-pq-sort from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-22T13:01:17Z F64-NE-api: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T13:01:18Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T13:01:35Z F64-NE-api: model size in memory before the refresh: 91.9 MB
2026-11-22T13:01:35Z F64-NE-api: refresh started, request 0f2d3e9c-93e3-432c-b506-d91625152072
2026-11-22T13:05:16Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T13:05:16Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T13:07:53Z F64-NE-api: ExecutionMetrics event found
2026-11-22T13:07:55Z F64-NE-api: model size in memory right after the refresh: 91.9 MB
```
