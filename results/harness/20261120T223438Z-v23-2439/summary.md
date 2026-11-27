# Harness run 20261120T223438Z-v23-2439

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 5339a180-8cbb-4a30-8927-ec963903c1ee
- Refresh parallelism requested: 6

## Pro

- Result: **failed** (other)
- Peak n/a, Power Query n/a, duration 10 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 3dd138b6-0074-41c7-9e52-e119e58bf681, 2026-11-20T22:35:45.727Z to 2026-11-20T22:45:23.303Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v23-dax-calc-tables on Pro data-10m-v1: failed, peak n/a (2026-11-18T12:20:26Z).
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

Error text:

```
Unable to save the changes since the new dataset of size 1091 MB exceeds the limit of 1024 MB. If the dataset is hosted on a PowerBI Premium capacity, you may also reach out to your capacity administrator to see if the limit can be adjusted.
```

**Screenshot: the refresh error of v23-dax-calc-tables on Pro in the service (semantic model > Refresh history > error details), saved as docs/screenshots/pro-v23-dax-calc-tables-refresh-error.png**

## Log

```
2026-11-20T22:35:13Z run 20261120T223438Z-v23-2439: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T22:35:15Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T22:35:34Z Pro: updated v23-dax-calc-tables from the F64 workspace (16 files)
2026-11-20T22:35:36Z Pro: v23-dax-calc-tables is bba19b1a-80c0-4e0d-9deb-14134f1a4c29, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:35:45Z Pro: model size in memory before the refresh: None MB
2026-11-20T22:35:45Z Pro: standard refresh started
2026-11-20T22:45:47Z Pro: refresh failed (Failed) other
```
