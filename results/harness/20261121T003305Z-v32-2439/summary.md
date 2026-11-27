# Harness run 20261121T003305Z-v32-2439

- Task: refresh
- Variant: v32-calc-columns-aggregate
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: bcd9d164-0916-4acf-8ba1-66574f6bdb06
- Refresh parallelism requested: 6

## Pro

- Result: **failed** (other)
- Peak n/a, Power Query n/a, duration 9 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 7c70d365-dfaa-4ff4-91e0-1477f297c376, 2026-11-21T00:36:35.88Z to 2026-11-21T00:45:17.737Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v32-calc-columns-aggregate on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

Error text:

```
Unable to save the changes since the new dataset of size 1673 MB exceeds the limit of 1024 MB. If the dataset is hosted on a PowerBI Premium capacity, you may also reach out to your capacity administrator to see if the limit can be adjusted.
```

**Screenshot: the refresh error of v32-calc-columns-aggregate on Pro in the service (semantic model > Refresh history > error details), saved as docs/screenshots/pro-v32-calc-columns-aggregate-refresh-error.png**

## Log

```
2026-11-21T00:35:38Z run 20261121T003305Z-v32-2439: variant=v32-calc-columns-aggregate data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T00:35:41Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T00:36:14Z Pro: updated v32-calc-columns-aggregate from the F64 workspace (12 files)
2026-11-21T00:36:15Z Pro: v32-calc-columns-aggregate is 2d29c913-d071-455f-bc94-f8955108bb1b, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:36:35Z Pro: model size in memory before the refresh: None MB
2026-11-21T00:36:35Z Pro: standard refresh started
2026-11-21T00:45:37Z Pro: refresh failed (Failed) other
```
