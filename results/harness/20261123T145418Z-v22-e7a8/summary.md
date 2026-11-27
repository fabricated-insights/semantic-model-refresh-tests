# Harness run 20261123T145418Z-v22-e7a8

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 5a39cb86-0d0a-4340-b5ca-53ee909bfd58
- Refresh parallelism requested: 6

## F2

- Result: **failed** (resource governance)
- Peak n/a, Power Query n/a, duration 0 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 34a0472e-3272-493d-9fa8-5bbccd40a0ff, 2026-11-23T14:55:34.543 to 2026-11-23T14:55:47.683, workspace at a5063ba, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v22-dax-calc-columns on F2 data-10m-v1: refreshed, peak n/a (2026-11-23T14:53:34Z).
  - **FLAG: result changed from refreshed to failed**
- No v00-baseline harness run with a measured peak on F2 data-10m-v1 to compare with.
- Model size in memory when the full refresh started: 1,030 MB. The refresh may use the SKU maximum minus this: 2,036 MB on F2.
- Engine cancelled at 2,035 MB against a limit of 1,818 MB (database size before the command 1,253 MB).

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 2035 MB, memory limit 1818 MB, database size before command execution 1253 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The command has been canceled.. The exception was raised by the IDataReader interface. Please review the error message and provider documentation for further information and corrective action.
The command has been canceled.. The exception was raised by the IDataReader interface. Please review the error message and provider documentation for further information and corrective action.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 2035 MB, memory limit 1818 MB, database size before command execution 1253 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

**Screenshot: the refresh error of v22-dax-calc-columns on F2 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f2-v22-dax-calc-columns-resource-governance.png**

## Log

```
2026-11-23T14:55:03Z run 20261123T145418Z-v22-e7a8: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=e7a8ca52-c5ff-454e-9175-5dd58ad20e93
2026-11-23T14:55:14Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T14:55:16Z F2: v22-dax-calc-columns is 2d65ac78-c741-4dcf-8f03-cf8f3686d10f, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T14:55:34Z F2: model size in memory before the refresh: 1030.5 MB
2026-11-23T14:55:34Z F2: refresh started, request 34a0472e-3272-493d-9fa8-5bbccd40a0ff
2026-11-23T14:55:59Z F2: refresh failed (Failed) resource governance
```
