# Harness run 20261121T024119Z-v99p-2439

- Task: refresh
- Variant: v99p-high-cardinality
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 5a6099c7-54e7-4d1c-9bca-c6370969dd5f
- Refresh parallelism requested: 6

## Pro

- Result: **failed** (other)
- Peak n/a, Power Query n/a, duration 10 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 15b84b45-22f2-4ea9-90a1-27c9b5def043, 2026-11-21T02:42:31.597Z to 2026-11-21T02:52:32.617Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v99p-high-cardinality on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

Error text:

```
Unable to save the changes since the new dataset of size 1131 MB exceeds the limit of 1024 MB. If the dataset is hosted on a PowerBI Premium capacity, you may also reach out to your capacity administrator to see if the limit can be adjusted.
```

**Screenshot: the refresh error of v99p-high-cardinality on Pro in the service (semantic model > Refresh history > error details), saved as docs/screenshots/pro-v99p-high-cardinality-refresh-error.png**

## Log

```
2026-11-21T02:41:53Z run 20261121T024119Z-v99p-2439: variant=v99p-high-cardinality data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T02:41:55Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T02:42:14Z Pro: updated v99p-high-cardinality from the F64 workspace (17 files)
2026-11-21T02:42:17Z Pro: v99p-high-cardinality is 5489ea18-9291-4d57-a7b5-c8ad13e93441, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T02:42:31Z Pro: model size in memory before the refresh: None MB
2026-11-21T02:42:31Z Pro: standard refresh started
2026-11-21T02:52:32Z Pro: refresh failed (Failed) other
```
