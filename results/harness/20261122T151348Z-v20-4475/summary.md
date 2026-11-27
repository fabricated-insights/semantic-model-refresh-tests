# Harness run 20261122T151348Z-v20-4475

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: d9d020a1-e78b-4c6e-8595-c8d7b086a803
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,281 MB, Power Query 5,041 MB, duration 10 min, CPU 874 s, rows 2,561,140, model 72 MB (Backup step in SemanticModelLogs)
- Refresh request c10c03cf-896a-4fb4-8912-8f13f70956c7, 2026-11-22T15:16:26.4 to 2026-11-22T15:26:20.863, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v20-pq-sort on F64-NE-api data-1m-v1: refreshed, peak 5,191 MB (2026-11-22T13:07:54Z).
  - Peak change: +90 MB (+1.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T14:22:50Z): peak 5,281 MB vs 1,611 MB (+3,670 MB), Power Query 5,041 MB vs 1,592 MB, model 72 MB vs 73 MB.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 25,535 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (176%); F16 5,055 MB: OVER (104%); F32 10,175 MB: fits (52%); F64 25,535 MB: fits (21%); PPU 102,335 MB: fits (5%); F2-csv 3,001 MB: OVER (176%); F2-sql 3,001 MB: OVER (176%); F64-NE 25,535 MB: fits (21%); F64-NE-csv 25,535 MB: fits (21%); F64-NE-api 25,535 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    24584998-2f0b-4aa2-9a4e-3fac81630220 TabularSequencePoint        587.8     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        582.7    19.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        408.2    19.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        407.9    19.0 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        174.0     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          6.4     7.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          6.2     6.2       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.8     1.6       0
                                                                                       Commit          4.2     0.0       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          3.8     0.7       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          3.1     0.2       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          3.1     0.0       0
```

## Log

```
2026-11-22T15:14:13Z run 20261122T151348Z-v20-4475: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T15:14:16Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T15:14:35Z F64-NE-api: updated v20-pq-sort from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-22T15:16:07Z F64-NE-api: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T15:16:07Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T15:16:26Z F64-NE-api: model size in memory before the refresh: 65.3 MB
2026-11-22T15:16:26Z F64-NE-api: refresh started, request c10c03cf-896a-4fb4-8912-8f13f70956c7
2026-11-22T15:26:38Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T15:26:38Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T15:28:13Z F64-NE-api: ExecutionMetrics event found
2026-11-22T15:28:32Z F64-NE-api: model size in memory right after the refresh: 91.9 MB
```
