# Harness run 20261122T120952Z-v99q-4475

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: b24633dc-ebe4-4c7d-bb62-f3d508964035
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 3,528 MB, Power Query 3,296 MB, duration 2 min, CPU 287 s, rows 22,055,454, model 114 MB (Backup step in SemanticModelLogs)
- Refresh request d1fc122e-7f03-4efa-81b6-faeb2e067271, 2026-11-22T12:12:55.157 to 2026-11-22T12:15:24.35, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99q-customer-stats on F64-NE-api data-1m-v1.
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 3,528 MB vs 1,704 MB (+1,824 MB), Power Query 3,296 MB vs 1,680 MB, model 114 MB vs 73 MB.
- Model size in memory when the full refresh started: 127 MB. The refresh may use the SKU maximum minus this: 25,473 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,939 MB: OVER (120%); F16 4,993 MB: fits (71%); F32 10,113 MB: fits (35%); F64 25,473 MB: fits (14%); PPU 102,273 MB: fits (3%); F2-csv 2,939 MB: OVER (120%); F2-sql 2,939 MB: OVER (120%); F64-NE 25,473 MB: fits (14%); F64-NE-csv 25,473 MB: fits (14%); F64-NE-api 25,473 MB: fits (14%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  24ce3bd1-f437-468e-b75f-65f35bd91c65 TabularSequencePoint        136.8     0.2       0
                         Customer Stats.Customer Stats       TabularRefresh        131.8     2.6       0
                         Customer Stats.Customer Stats           ExecuteSql        112.3     0.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         68.2    22.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         65.3    22.5       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         64.9    22.3 2349091
                         Customer Stats.Customer Stats              Process         19.1     2.5       0
                         Customer Stats.Customer Stats             ReadData         18.3     2.0  471482
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.4    10.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          8.2     8.2       0
                                Sales.Sales Line Label       TabularRefresh          6.0     5.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          5.5     2.2       0
```

## Log

```
2026-11-22T12:10:27Z run 20261122T120952Z-v99q-4475: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T12:10:30Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T12:11:05Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (17 files)
2026-11-22T12:12:37Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T12:12:37Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T12:12:55Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-22T12:12:55Z F64-NE-api: refresh started, request d1fc122e-7f03-4efa-81b6-faeb2e067271
2026-11-22T12:15:35Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T12:15:36Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T12:17:11Z F64-NE-api: ExecutionMetrics event found
2026-11-22T12:17:13Z F64-NE-api: model size in memory right after the refresh: 162.1 MB
```
