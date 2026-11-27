# Harness run 20261123T150642Z-v21-443b

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 440d29f2-97c1-4eaa-af20-b0bd0a66e9a3
- Refresh parallelism requested: 1

## F2

- Result: **failed** (resource governance)
- Peak n/a, Power Query n/a, duration 1 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 9b52b54b-9590-451a-a895-a325ebdb2160, 2026-11-23T15:09:39.147 to 2026-11-23T15:10:54.133, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: refresh API
- No earlier harness run of v21-pq-group-by on F2 data-1m-v1.
- No v00-baseline harness run with a measured peak on F2 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 3,066 MB on F2.
- Engine cancelled at 3,314 MB against a limit of 3,066 MB (database size before the command 5 MB).

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 3314 MB, memory limit 3066 MB, database size before command execution 5 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The command has been canceled.. The exception was raised by the IDataReader interface. Please review the error message and provider documentation for further information and corrective action.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

**Screenshot: the refresh error of v21-pq-group-by on F2 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f2-v21-pq-group-by-resource-governance.png**

## Log

```
2026-11-23T15:09:01Z run 20261123T150642Z-v21-443b: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=443bc500-0130-46c6-8d6f-0af20ae2c11c
2026-11-23T15:09:08Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T15:09:11Z F2: v21-pq-group-by is de26f347-4353-4883-b575-ab1288cb885e, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T15:09:39Z F2: model size in memory before the refresh: 0.0 MB
2026-11-23T15:09:39Z F2: refresh started, request 9b52b54b-9590-451a-a895-a325ebdb2160
2026-11-23T15:11:19Z F2: refresh failed (Failed) resource governance
```
