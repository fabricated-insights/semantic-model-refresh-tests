# Harness run 20261121T183934Z-v18-c057

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: ca07986c-974f-422f-a729-6038cb71e1ab
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,952 MB, Power Query 1,946 MB, duration 12 min, CPU 1,126 s, rows 25,507,430, model 782 MB (Backup step in SemanticModelLogs)
- Refresh request 29ff2002-dc30-484b-bfde-b78d9f6df3ba, 2026-11-21T18:42:06.853 to 2026-11-21T18:54:02.15, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v18-pq-10m-summary on F64-NE-api data-10m-v1.
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T17:50:16Z): peak 1,952 MB vs 1,092 MB (+860 MB), Power Query 1,946 MB vs 604 MB, model 782 MB vs 783 MB.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: fits (64%); F16 5,120 MB: fits (38%); F32 10,240 MB: fits (19%); F64 25,600 MB: fits (8%); PPU 102,400 MB: fits (2%); F2-csv 3,066 MB: fits (64%); F2-sql 3,066 MB: fits (64%); F64-NE 25,600 MB: fits (8%); F64-NE-csv 25,600 MB: fits (8%); F64-NE-api 25,600 MB: fits (8%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec     Rows
                                    37127252-994e-449c-81a8-0167affba946 TabularSequencePoint        699.2     0.1        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        691.8   187.0        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        686.1   187.0        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        683.0   186.9 23719935
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        136.5   149.3        0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        134.8   134.7        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         59.7    25.6        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         54.3    25.6        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         49.6    25.1  1679846
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh         11.4     0.6        0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b       TabularRefresh         11.0     0.1        0
                    Product.Product-9730db17-a88f-43ad-b6f2-50ae8a679b18       TabularRefresh         10.9     0.1        0
```

## Log

```
2026-11-21T18:40:11Z run 20261121T183934Z-v18-c057: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T18:40:13Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T18:40:18Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (13 files)
2026-11-21T18:41:49Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T18:41:49Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T18:42:06Z F64-NE-api: model size in memory before the refresh: 0.0 MB
2026-11-21T18:42:06Z F64-NE-api: refresh started, request 29ff2002-dc30-484b-bfde-b78d9f6df3ba
2026-11-21T18:54:18Z F64-NE-api: refresh refreshed (Completed) 
2026-11-21T18:54:19Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T18:55:54Z F64-NE-api: ExecutionMetrics event found
2026-11-21T18:56:13Z F64-NE-api: model size in memory right after the refresh: 704.6 MB
```
