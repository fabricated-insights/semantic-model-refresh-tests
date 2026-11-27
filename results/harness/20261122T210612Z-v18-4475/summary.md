# Harness run 20261122T210612Z-v18-4475

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 3f7fdb13-63ff-4a92-85f2-d7484c751926
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,775 MB, Power Query 1,763 MB, duration 19 min, CPU 1,981 s, rows 25,507,430, model 778 MB (Backup step in SemanticModelLogs)
- Refresh request cccdabd5-0719-41f2-95d8-37309f528dde, 2026-11-22T21:10:53.827 to 2026-11-22T21:30:28.51, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v18-pq-10m-summary on F64-NE-api data-10m-v1: refreshed, peak 1,095 MB (2026-11-22T05:59:18Z).
  - Peak change: +680 MB (+62.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-22T20:10:16Z): peak 1,775 MB vs 1,659 MB (+116 MB), Power Query 1,763 MB vs 1,477 MB, model 778 MB vs 778 MB.
- Model size in memory when the full refresh started: 708 MB. The refresh may use the SKU maximum minus this: 24,892 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,358 MB: fits (75%); F16 4,412 MB: fits (40%); F32 9,532 MB: fits (19%); F64 24,892 MB: fits (7%); PPU 101,692 MB: fits (2%); F2-csv 2,358 MB: fits (75%); F2-sql 2,358 MB: fits (75%); F64-NE 24,892 MB: fits (7%); F64-NE-csv 24,892 MB: fits (7%); F64-NE-api 24,892 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec     Rows
                  37127252-994e-449c-81a8-0167affba946 TabularSequencePoint       1155.4     0.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh       1148.2   184.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process       1145.5   184.1        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData       1142.0   184.1 23719935
                 Store Year Summary.Store Year Summary       TabularRefresh        360.8     0.1        0
                 Store Year Summary.Store Year Summary           ExecuteSql        360.5     0.0        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData        143.5   156.2        0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq        141.8   141.7        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh         70.0    25.1        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process         67.0    25.0        0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData         63.1    24.6  1679846
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba      CompressSegment          9.5    18.4        0
```

## Log

```
2026-11-22T21:08:17Z run 20261122T210612Z-v18-4475: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T21:08:20Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T21:08:55Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (13 files)
2026-11-22T21:10:27Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T21:10:27Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T21:10:53Z F64-NE-api: model size in memory before the refresh: 707.6 MB
2026-11-22T21:10:53Z F64-NE-api: refresh started, request cccdabd5-0719-41f2-95d8-37309f528dde
2026-11-22T21:30:37Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T21:30:37Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T21:32:12Z F64-NE-api: ExecutionMetrics event found
2026-11-22T21:32:15Z F64-NE-api: model size in memory right after the refresh: 700.0 MB
```
