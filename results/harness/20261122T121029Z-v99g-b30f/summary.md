# Harness run 20261122T121029Z-v99g-b30f

- Task: refresh
- Variant: v99g-sales-copy
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"}
- Notebook run: 524f0ce8-c823-49dd-9354-d9bc5f38d416
- Refresh parallelism requested: 6

## F64

- Result: **refreshed** 
- Peak 22,858 MB, Power Query 22,741 MB, duration 11 min, CPU 1,901 s, rows 38,422,496, model 534 MB (Backup step in SemanticModelLogs)
- Refresh request eefee0a8-a7b1-42ce-a9f1-df48c110bbea, 2026-11-22T12:13:30.533 to 2026-11-22T12:24:48.823, workspace at 3f3664b, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99g-sales-copy on F64 data-1m-v1: failed, peak 236 MB (2026-11-20T15:13:03Z).
  - Peak change: +22,622 MB (+9585.6%). **FLAG: peak changed by more than 1%**
  - **FLAG: result changed from failed to refreshed**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 22,858 MB vs 667 MB (+22,191 MB), Power Query 22,741 MB vs 592 MB, model 534 MB vs 73 MB.
- Model size in memory when the full refresh started: 543 MB. The refresh may use the SKU maximum minus this: 25,057 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,523 MB: OVER (906%); F16 4,577 MB: OVER (499%); F32 9,697 MB: OVER (236%); F64 25,057 MB: fits (91%); PPU 101,857 MB: fits (22%); F2-csv 2,523 MB: OVER (906%); F2-sql 2,523 MB: OVER (906%); F64-NE 25,057 MB: fits (91%); F64-NE-csv 25,057 MB: fits (91%); F64-NE-api 25,057 MB: fits (91%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                          Object  OperationDetailName  DurationSec  CpuSec    Rows
            7019bbb5-e7cd-4985-bc14-7af18c43cc4e TabularSequencePoint        668.3     0.2       0
                           Sales Flat.Sales Flat       TabularRefresh        652.6    36.6       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        537.8    13.4       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        368.0    13.3       0
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        367.9    13.3 2349091
                           Sales Flat.Sales Flat           ExecuteSql        337.7     0.0       0
                           Sales Flat.Sales Flat              Process        314.7    36.6       0
                           Sales Flat.Sales Flat             ReadData        314.5    36.6 2349091
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        169.7     0.0       0
                   Customer Stats.Customer Stats       TabularRefresh        169.1     1.3       0
                   Customer Stats.Customer Stats           ExecuteSql         99.1     0.0       0
                   Customer Stats.Customer Stats              Process         69.9     1.3       0
```

## Log

```
2026-11-22T12:12:45Z run 20261122T121029Z-v99g-b30f: variant=v99g-sales-copy data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a"} pipeline_run=b30f4c80-5266-4e8b-a447-a26338dde8cd
2026-11-22T12:12:58Z F64: workspace already at 3f3664b0c9f3f69adfe71227615b57f4f9e5871a
2026-11-22T12:13:05Z F64: v99g-sales-copy is 7019bbb5-e7cd-4985-bc14-7af18c43cc4e, DataTag reads back data-1m-v1, SourceType parquet
2026-11-22T12:13:30Z F64: model size in memory before the refresh: 542.7 MB
2026-11-22T12:13:30Z F64: refresh started, request eefee0a8-a7b1-42ce-a9f1-df48c110bbea
2026-11-22T12:25:12Z F64: refresh refreshed (Completed) 
2026-11-22T12:25:12Z F64: monitoring database Monitoring KQL database
2026-11-22T12:27:49Z F64: ExecutionMetrics event found
2026-11-22T12:27:51Z F64: model size in memory right after the refresh: 660.7 MB
```
