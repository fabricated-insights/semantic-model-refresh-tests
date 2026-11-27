# Harness run 20261121T012404Z-v36-2439

- Task: refresh
- Variant: v36-calc-summary-month-grain
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 46038566-73d2-4ded-92ca-cd9db72c71a0
- Refresh parallelism requested: 6

## Pro

- Result: **failed** (other)
- Peak n/a, Power Query n/a, duration 10 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request f9d7925a-56dc-44aa-9432-df9b74b5d0a0, 2026-11-21T01:25:05.513Z to 2026-11-21T01:34:51.943Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v36-calc-summary-month-grain on Pro data-10m-v1: failed, peak n/a (2026-11-20T15:10:44Z).
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

Error text:

```
Unable to save the changes since the new dataset of size 1099 MB exceeds the limit of 1024 MB. If the dataset is hosted on a PowerBI Premium capacity, you may also reach out to your capacity administrator to see if the limit can be adjusted.
```

**Screenshot: the refresh error of v36-calc-summary-month-grain on Pro in the service (semantic model > Refresh history > error details), saved as docs/screenshots/pro-v36-calc-summary-month-grain-refresh-error.png**

## Log

```
2026-11-21T01:24:41Z run 20261121T012404Z-v36-2439: variant=v36-calc-summary-month-grain data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T01:24:43Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T01:24:52Z Pro: updated v36-calc-summary-month-grain from the F64 workspace (16 files)
2026-11-21T01:24:54Z Pro: v36-calc-summary-month-grain is a8869fbf-57b2-47cc-b053-c1fc95363f49, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:25:05Z Pro: model size in memory before the refresh: None MB
2026-11-21T01:25:05Z Pro: standard refresh started
2026-11-21T01:35:07Z Pro: refresh failed (Failed) other
```
