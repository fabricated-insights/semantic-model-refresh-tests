# Harness run 20261122T185541Z-v99o-4475

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 82d0814f-1d50-4d3f-97ab-346ab6e19a90
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 5,202 MB, Power Query 4,858 MB, duration 12 min, CPU 1,151 s, rows 21,583,972, model 100 MB (Backup step in SemanticModelLogs)
- Refresh request 2e1f78cc-f061-41a1-9e38-75cbfb263637, 2026-11-22T18:58:28.51 to 2026-11-22T19:11:02.517, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99o-sorts on F64-NE-api data-1m-v1: refreshed, peak 5,215 MB (2026-11-22T18:55:11Z).
  - Peak change: -13 MB (-0.2%).
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T16:58:16Z): peak 5,202 MB vs 1,860 MB (+3,342 MB), Power Query 4,858 MB vs 1,844 MB, model 100 MB vs 73 MB.
- Model size in memory when the full refresh started: 134 MB. The refresh may use the SKU maximum minus this: 25,466 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,932 MB: OVER (177%); F16 4,986 MB: OVER (104%); F32 10,106 MB: fits (51%); F64 25,466 MB: fits (20%); PPU 102,266 MB: fits (5%); F2-csv 2,932 MB: OVER (177%); F2-sql 2,932 MB: OVER (177%); F64-NE 25,466 MB: fits (20%); F64-NE-csv 25,466 MB: fits (20%); F64-NE-api 25,466 MB: fits (20%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    cb700bff-9d18-48b8-92d9-3119c94eb1ad TabularSequencePoint        744.5     0.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        707.0    22.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        536.8    22.8       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        536.4    22.6 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        169.7     0.0       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          8.3     1.8       0
                                                  Sales.Sales Line Label       TabularRefresh          5.7     5.5       0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          5.6     0.7       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          5.4     6.9       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          5.1     5.1       0
                        Store.Store-4e2fa8b8-517f-4c17-ae5a-7d36051099bc       TabularRefresh          4.8     0.1       0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh          4.8     0.1       0
```

## Log

```
2026-11-22T18:56:16Z run 20261122T185541Z-v99o-4475: variant=v99o-sorts data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T18:56:19Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T18:56:38Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-22T18:58:09Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T18:58:10Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T18:58:28Z F64-NE-api: model size in memory before the refresh: 133.8 MB
2026-11-22T18:58:28Z F64-NE-api: refresh started, request 2e1f78cc-f061-41a1-9e38-75cbfb263637
2026-11-22T19:11:10Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T19:11:10Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T19:12:46Z F64-NE-api: ExecutionMetrics event found
2026-11-22T19:13:21Z F64-NE-api: model size in memory right after the refresh: 133.8 MB
```
