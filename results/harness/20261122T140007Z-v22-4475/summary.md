# Harness run 20261122T140007Z-v22-4475

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 0df97ca3-e73f-4f10-8eac-3d460c67caf2
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **refreshed** 
- Peak 1,853 MB, Power Query 1,843 MB, duration 1 min, CPU 125 s, rows 21,353,868, model 101 MB (Backup step in SemanticModelLogs)
- Refresh request 265f7fe6-6674-42dd-8914-9848ab13f695, 2026-11-22T14:03:06.99 to 2026-11-22T14:04:25.73, workspace at ?, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v22-dax-calc-columns on F64-NE-api data-1m-v1: refreshed, peak 751 MB (2026-11-22T13:59:20Z).
  - Peak change: +1,102 MB (+146.7%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64-NE-api data-1m-v1 (2026-11-22T11:54:02Z): peak 1,853 MB vs 1,704 MB (+149 MB), Power Query 1,843 MB vs 1,680 MB, model 101 MB vs 73 MB.
- Model size in memory when the full refresh started: 133 MB. The refresh may use the SKU maximum minus this: 25,467 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,933 MB: fits (63%); F16 4,987 MB: fits (37%); F32 10,107 MB: fits (18%); F64 25,467 MB: fits (7%); PPU 102,267 MB: fits (2%); F2-csv 2,933 MB: fits (63%); F2-sql 2,933 MB: fits (63%); F64-NE 25,467 MB: fits (7%); F64-NE-csv 25,467 MB: fits (7%); F64-NE-api 25,467 MB: fits (7%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Slowest steps:

```
                                                Object  OperationDetailName  DurationSec  CpuSec    Rows
                  8713625c-fd40-471b-aaf2-6154fb1bc18f TabularSequencePoint         67.7     0.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba       TabularRefresh         59.2    24.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba              Process         57.8    24.0       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             ReadData         57.3    23.8 2349091
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba    AnalyzeEncodeData          8.9    11.1       0
      Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba             VertiPaq          8.7     8.7       0
                                Sales.Sales Line Label       TabularRefresh          6.5     6.2       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59       TabularRefresh          4.0     1.9       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59              Process          2.7     1.8       0
                                   Sales.Customer Name       TabularRefresh          2.7     2.3       0
Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             ReadData          2.6     1.8  104990
                                    Sales.Product Name       TabularRefresh          1.8     1.8       0
```

## Log

```
2026-11-22T14:00:55Z run 20261122T140007Z-v22-4475: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "3f3664b0c9f3f69adfe71227615b57f4f9e5871a", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=44757829-34e6-4827-a68a-436df2466dd6
2026-11-22T14:00:59Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T14:01:17Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-22T14:02:48Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-22T14:02:48Z F64-NE-api: SQL source bound to the shared connection
2026-11-22T14:03:06Z F64-NE-api: model size in memory before the refresh: 132.6 MB
2026-11-22T14:03:07Z F64-NE-api: refresh started, request 265f7fe6-6674-42dd-8914-9848ab13f695
2026-11-22T14:04:47Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T14:04:47Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T14:06:22Z F64-NE-api: ExecutionMetrics event found
2026-11-22T14:06:24Z F64-NE-api: model size in memory right after the refresh: 132.6 MB
```
