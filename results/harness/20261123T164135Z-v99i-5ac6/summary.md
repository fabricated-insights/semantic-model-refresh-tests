# Harness run 20261123T164135Z-v99i-5ac6

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 8f02af0e-4b85-47c3-8c09-510cf0409a5e
- Refresh parallelism requested: 6

## F64

- Result: **failed** (resource governance)
- Peak 24,888 MB, Power Query 24,819 MB, duration 6 min, CPU 1,277 s, rows 10,559,477, model n/a (no size)
- Refresh request 13022b2b-9f2d-4a80-b49b-5ba045080f30, 2026-11-23T16:44:15.04 to 2026-11-23T16:50:12.51, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- Previous harness run of v99i-buffer-stg-sales on F64 data-1m-v1: failed, peak 15,646 MB (2026-11-20T15:25:34Z).
  - Peak change: +9,242 MB (+59.1%). **FLAG: peak changed by more than 1%**
- Against v00-baseline on F64 data-1m-v1 (2026-11-20T11:27:17Z): peak 24,888 MB vs 667 MB (+24,221 MB), Power Query 24,819 MB vs 592 MB, model n/a vs 73 MB.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 24,939 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,405 MB: OVER (1035%); F16 4,459 MB: OVER (558%); F32 9,579 MB: OVER (260%); F64 24,939 MB: fits (100%); PPU 101,739 MB: fits (24%); F2-csv 2,405 MB: OVER (1035%); F2-sql 2,405 MB: OVER (1035%); F64-NE 24,939 MB: fits (100%); F64-NE-csv 24,939 MB: fits (100%); F64-NE-api 24,939 MB: fits (100%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 24902 MB, memory limit 24891 MB, database size before command execution 708 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 24902 MB, memory limit 24891 MB, database size before command execution 708 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 24902 MB, memory limit 24891 MB, database size before command execution 708 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Steps running or failed when it stopped:

```
                                          Object      OperationDetailName                        Began Ended EndStatus
            fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056     TabularSequencePoint 2026-11-23T16:44:16.8924038Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba           TabularRefresh 2026-11-23T16:44:17.1038235Z  None          
                           Sales Flat.Sales Flat           TabularRefresh 2026-11-23T16:44:17.1361236Z  None          
                           Sales Flat.Sales Flat               ExecuteSql 2026-11-23T16:44:17.2542818Z  None          
Sales.Sales-4929449f-be0b-48cf-a44e-c644698415ba               ExecuteSql 2026-11-23T16:44:17.2773188Z  None          
                   Customer Stats.Customer Stats           TabularRefresh 2026-11-23T16:44:18.7802542Z  None          
                   Customer Stats.Customer Stats               ExecuteSql  2026-11-23T16:44:18.820771Z  None          
      Model.15d460ac-5121-4fa3-9240-b70400d77763 RelationshipBuildPrepare 2026-11-23T16:44:22.0974951Z  None          
      Model.55fa90e1-00c5-4666-8bc8-dde516c69228 RelationshipBuildPrepare 2026-11-23T16:44:22.1034945Z  None          
      Model.a7c057d3-ede2-4fdd-812a-d5be2dc1569f RelationshipBuildPrepare 2026-11-23T16:44:22.1122292Z  None          
      Model.7a71d08b-0c26-46a2-b754-69b8e39a97f9 RelationshipBuildPrepare 2026-11-23T16:44:24.5198762Z  None          
```

Slowest steps:

```
                                                                  Object OperationDetailName  DurationSec  CpuSec     Rows
                                     Product Date Grid.Product Date Grid            VertiPaq         10.4    10.3        0
                                     Product Date Grid.Product Date Grid      TabularRefresh          8.6     7.9        0
                                     Product Date Grid.Product Date Grid             Process          8.6     7.9        0
                                     Product Date Grid.Product Date Grid            ReadData          7.8     7.8 10113306
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59      TabularRefresh          6.7     2.0        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59             Process          5.7     1.9        0
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59            ReadData          5.6     1.8   104990
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be      TabularRefresh          1.9     0.7        0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be             Process          1.0     0.6        0
                          Date.Date-44d762f0-a871-4687-b253-096276d9658b      TabularRefresh          1.0     0.1        0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be            ReadData          0.9     0.6   100450
                  Customer.Customer-bee8b62a-fee2-49b8-a0b6-5518e67a2d59          ExecuteSql          0.8     0.0        0
```

**Screenshot: the refresh error of v99i-buffer-stg-sales on F64 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-v99i-buffer-stg-sales-resource-governance.png**

## Log

```
2026-11-23T16:43:30Z run 20261123T164135Z-v99i-5ac6: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T16:43:45Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T16:43:46Z F64: v99i-buffer-stg-sales is fe4b7ed4-bbdc-48ba-aa51-e9eae49eb056, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T16:44:14Z F64: model size in memory before the refresh: 660.7 MB
2026-11-23T16:44:15Z F64: refresh started, request 13022b2b-9f2d-4a80-b49b-5ba045080f30
2026-11-23T16:50:26Z F64: refresh failed (Failed) resource governance
2026-11-23T16:50:26Z F64: monitoring database Monitoring KQL database
2026-11-23T16:52:02Z F64: ExecutionMetrics event found
```
