# Harness run 20261123T151206Z-v21-443b

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 05ce4e09-2a0c-4785-a60e-9f4922a0d38c
- Refresh parallelism requested: 2

## F2

- Result: **failed** (resource governance)
- Peak n/a, Power Query n/a, duration 1 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 2b8e511c-0856-4c0d-90a6-a8481815552d, 2026-11-23T15:15:03.69 to 2026-11-23T15:16:02.75, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: refresh API
- No earlier harness run of v21-pq-group-by on F2 data-1m-v1.
- No v00-baseline harness run with a measured peak on F2 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 3,066 MB on F2.
- Engine cancelled at 3,152 MB against a limit of 3,066 MB (database size before the command 5 MB).

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 3152 MB, memory limit 3066 MB, database size before command execution 5 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 3152 MB, memory limit 3066 MB, database size before command execution 5 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 3152 MB, memory limit 3066 MB, database size before command execution 5 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

**Screenshot: the refresh error of v21-pq-group-by on F2 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f2-v21-pq-group-by-resource-governance.png**

## Log

```
2026-11-23T15:14:24Z run 20261123T151206Z-v21-443b: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=443bc500-0130-46c6-8d6f-0af20ae2c11c
2026-11-23T15:14:34Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T15:14:35Z F2: v21-pq-group-by is de26f347-4353-4883-b575-ab1288cb885e, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T15:15:03Z F2: model size in memory before the refresh: 0.0 MB
2026-11-23T15:15:03Z F2: refresh started, request 2b8e511c-0856-4c0d-90a6-a8481815552d
2026-11-23T15:16:14Z F2: refresh failed (Failed) resource governance
```
