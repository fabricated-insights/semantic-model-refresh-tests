# Harness run 20261123T145910Z-v20-443b

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 09defacf-5957-4e37-ad42-a04a9cb9813d
- Refresh parallelism requested: 1

## F2

- Result: **failed** (resource governance)
- Peak n/a, Power Query n/a, duration 1 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 833c3bf9-b18c-487a-b9d0-d37d0079e99f, 2026-11-23T15:00:11.633 to 2026-11-23T15:01:28.98, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: refresh API
- No earlier harness run of v20-pq-sort on F2 data-1m-v1.
- No v00-baseline harness run with a measured peak on F2 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 3,066 MB on F2.
- Engine cancelled at 3,161 MB against a limit of 3,067 MB (database size before the command 4 MB).

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 3161 MB, memory limit 3067 MB, database size before command execution 4 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

**Screenshot: the refresh error of v20-pq-sort on F2 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f2-v20-pq-sort-resource-governance.png**

## Log

```
2026-11-23T14:59:44Z run 20261123T145910Z-v20-443b: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=443bc500-0130-46c6-8d6f-0af20ae2c11c
2026-11-23T14:59:51Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T14:59:53Z F2: v20-pq-sort is e70f98a2-f0fa-4535-9cdb-7f162422b8cc, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T15:00:11Z F2: model size in memory before the refresh: 0.0 MB
2026-11-23T15:00:11Z F2: refresh started, request 833c3bf9-b18c-487a-b9d0-d37d0079e99f
2026-11-23T15:01:52Z F2: refresh failed (Failed) resource governance
```
