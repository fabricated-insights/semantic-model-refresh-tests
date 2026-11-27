# Harness run 20261125T140231Z-v19b-c166

- Task: refresh
- Variant: v19b-rfm-only-1m
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 03eda172-6e79-4e2c-86e4-26c36e307091
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 530 MB, Power Query 510 MB, duration 2 min, CPU 180 s, rows 2,561,255, model 73 MB (Backup step in XMLA trace)
- Refresh request 4d6aaed1-6728-46d9-80cc-4988598b713a, 2026-11-25T14:03:43.1 to 2026-11-25T14:06:20.597, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v19b-rfm-only-1m on PPU data-1m-v1: refreshed, peak 523 MB (2026-11-25T07:40:08Z).
  - Peak change: +7 MB (+1.3%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 66 MB. The refresh may use the SKU maximum minus this: 102,334 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,000 MB: fits (18%); F16 5,054 MB: fits (10%); F32 10,174 MB: fits (5%); F64 25,534 MB: fits (2%); PPU 102,334 MB: fits (1%); F2-csv 3,000 MB: fits (18%); F2-sql 3,000 MB: fits (18%); F64-NE 25,534 MB: fits (2%); F64-NE-csv 25,534 MB: fits (2%); F64-NE-api 25,534 MB: fits (2%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  7edf91f5-e219-4d7b-81f7-c11aa530b720 TabularSequencePoint        148.4     0.1       0
                       PQ Customer RFM.PQ Customer RFM           ExecuteSql         77.8     0.0       0
                       PQ Customer RFM.PQ Customer RFM       TabularRefresh         77.8     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         61.9    19.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         61.5    19.2       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         61.0    19.0 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData         11.0    12.3       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq         10.9    10.8       0
                                                  <NA>               Commit          5.3     0.0    <NA>
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          3.1     1.8       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.7     1.7       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.6     1.7  104990
```

## Log

```
2026-11-25T14:03:03Z run 20261125T140231Z-v19b-c166: variant=v19b-rfm-only-1m data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T14:03:13Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T14:03:17Z PPU: v19b-rfm-only-1m is 7edf91f5-e219-4d7b-81f7-c11aa530b720, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T14:03:39Z PPU: model size in memory before the refresh: 66.2 MB
2026-11-25T14:03:42Z PPU: trace started (full)
2026-11-25T14:03:43Z PPU: refresh started, request 4d6aaed1-6728-46d9-80cc-4988598b713a
2026-11-25T14:06:23Z PPU: refresh refreshed (Completed) 
2026-11-25T14:06:54Z PPU: trace captured 276 events: ProgressReportEnd 256, ExecutionMetrics 10, CommandEnd 10
2026-11-25T14:06:55Z PPU: model size in memory right after the refresh: 93.7 MB
```
