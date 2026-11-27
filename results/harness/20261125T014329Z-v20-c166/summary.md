# Harness run 20261125T014329Z-v20-c166

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: da0ab32d-0d4f-42de-b973-26b7b8a33e3f
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak 5,247 MB, Power Query 5,081 MB, duration 5 min, CPU 320 s, rows 2,561,140, model 72 MB (Backup step in XMLA trace)
- Refresh request 219af744-717f-4333-9c0d-5e330590171f, 2026-11-25T01:44:41.473 to 2026-11-25T01:49:22.09, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: XMLA trace ExecutionMetrics
- Previous harness run of v20-pq-sort on PPU data-1m-v1: refreshed, peak 5,177 MB (2026-11-24T18:58:35Z).
  - Peak change: +70 MB (+1.4%). **FLAG: peak changed by more than 1%**
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 65 MB. The refresh may use the SKU maximum minus this: 102,335 MB on PPU.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,001 MB: OVER (175%); F16 5,055 MB: OVER (104%); F32 10,175 MB: fits (52%); F64 25,535 MB: fits (21%); PPU 102,335 MB: fits (5%); F2-csv 3,001 MB: OVER (175%); F2-sql 3,001 MB: OVER (175%); F64-NE 25,535 MB: fits (21%); F64-NE-csv 25,535 MB: fits (21%); F64-NE-api 25,535 MB: fits (21%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                                  Object  OperationDetailName  DurationSec  CpuSec    Rows
                                    6507a4e8-9e64-476c-92dd-186299e9d72f TabularSequencePoint        271.3     0.1       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh        259.8    20.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process        148.9    20.2       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData        148.5    20.1 2349091
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           ExecuteSql        110.9     0.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          7.5     9.0       0
                        Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          7.3     7.3       0
                                                                    <NA>               Commit          5.0     0.0    <NA>
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          2.8     1.9       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.5     1.8       0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.3     1.8  104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be       TabularRefresh          1.9     0.5       0
```

## Log

```
2026-11-25T01:44:04Z run 20261125T014329Z-v20-c166: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T01:44:11Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T01:44:15Z PPU: v20-pq-sort is 6507a4e8-9e64-476c-92dd-186299e9d72f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T01:44:37Z PPU: model size in memory before the refresh: 65.3 MB
2026-11-25T01:44:41Z PPU: trace started (full)
2026-11-25T01:44:41Z PPU: refresh started, request 219af744-717f-4333-9c0d-5e330590171f
2026-11-25T01:49:22Z PPU: refresh refreshed (Completed) 
2026-11-25T01:49:53Z PPU: trace captured 268 events: ProgressReportEnd 236, ExecutionMetrics 22, CommandEnd 10
2026-11-25T01:49:55Z PPU: model size in memory right after the refresh: 91.9 MB
```
