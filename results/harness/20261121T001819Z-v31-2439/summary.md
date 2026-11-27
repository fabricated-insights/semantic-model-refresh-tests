# Harness run 20261121T001819Z-v31-2439

- Task: refresh
- Variant: v31-calc-columns-row
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: bc7a4f6f-84f1-4478-ab72-9156b18466d3
- Refresh parallelism requested: 6

## Pro

- Result: **failed** (other)
- Peak n/a, Power Query n/a, duration 11 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 21fd6d14-a03d-4c9a-9d1c-f2faf16a197b, 2026-11-21T00:21:32.887Z to 2026-11-21T00:32:12.91Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v31-calc-columns-row on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

Error text:

```
Unable to save the changes since the new dataset of size 1378 MB exceeds the limit of 1024 MB. If the dataset is hosted on a PowerBI Premium capacity, you may also reach out to your capacity administrator to see if the limit can be adjusted.
```

**Screenshot: the refresh error of v31-calc-columns-row on Pro in the service (semantic model > Refresh history > error details), saved as docs/screenshots/pro-v31-calc-columns-row-refresh-error.png**

## Log

```
2026-11-21T00:20:34Z run 20261121T001819Z-v31-2439: variant=v31-calc-columns-row data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T00:20:36Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T00:21:11Z Pro: updated v31-calc-columns-row from the F64 workspace (12 files)
2026-11-21T00:21:15Z Pro: v31-calc-columns-row is 9294e5ca-efe7-40c2-be3f-9ea4bb8bf562, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:21:32Z Pro: model size in memory before the refresh: None MB
2026-11-21T00:21:32Z Pro: standard refresh started
2026-11-21T00:32:34Z Pro: refresh failed (Failed) other
```
