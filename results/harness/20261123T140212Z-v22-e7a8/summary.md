# Harness run 20261123T140212Z-v22-e7a8

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 7bebcc02-2a13-4871-8707-25524ec48f3d
- Refresh parallelism requested: 6

## F2

- Result: **failed** (resource governance)
- Peak n/a, Power Query n/a, duration 0 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request a9c615b6-52eb-4ebe-9ed4-d04840f9473c, 2026-11-23T14:05:45.29 to 2026-11-23T14:05:58.78, workspace at a5063ba, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v22-dax-calc-columns on F2 data-10m-v1: refreshed, peak n/a (2026-11-23T14:01:42Z).
  - **FLAG: result changed from refreshed to failed**
- No v00-baseline harness run with a measured peak on F2 data-10m-v1 to compare with.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 2,036 MB on F2.
- Engine cancelled at 1,819 MB against a limit of 1,818 MB (database size before the command 1,253 MB).

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 1819 MB, memory limit 1818 MB, database size before command execution 1253 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 1818 MB, memory limit 1818 MB, database size before command execution 1253 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The current operation was cancelled because another operation in the transaction failed.
```

**Screenshot: the refresh error of v22-dax-calc-columns on F2 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f2-v22-dax-calc-columns-resource-governance.png**

## Log

```
2026-11-23T14:04:57Z run 20261123T140212Z-v22-e7a8: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=e7a8ca52-c5ff-454e-9175-5dd58ad20e93
2026-11-23T14:05:14Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T14:05:16Z F2: v22-dax-calc-columns is 2d65ac78-c741-4dcf-8f03-cf8f3686d10f, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T14:05:45Z F2: model size in memory before the refresh: 1030.5 MB
2026-11-23T14:05:45Z F2: refresh started, request a9c615b6-52eb-4ebe-9ed4-d04840f9473c
2026-11-23T14:06:10Z F2: refresh failed (Failed) resource governance
```
