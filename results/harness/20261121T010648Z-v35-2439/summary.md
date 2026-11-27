# Harness run 20261121T010648Z-v35-2439

- Task: refresh
- Variant: v35-calc-tables-four-copies
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a2e1e400-dac1-4198-bcc1-8e18cd4be1f2
- Refresh parallelism requested: 6

## Pro

- Result: **failed** (other)
- Peak n/a, Power Query n/a, duration 13 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 0448a38b-8ce9-4b1e-9087-46c16cdb6e71, 2026-11-21T01:10:08.84Z to 2026-11-21T01:23:25.32Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v35-calc-tables-four-copies on Pro data-10m-v1: failed, peak n/a (2026-11-20T14:52:23Z).
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

Error text:

```
Unable to save the changes since the new dataset of size 2195 MB exceeds the limit of 1024 MB. If the dataset is hosted on a PowerBI Premium capacity, you may also reach out to your capacity administrator to see if the limit can be adjusted.
```

**Screenshot: the refresh error of v35-calc-tables-four-copies on Pro in the service (semantic model > Refresh history > error details), saved as docs/screenshots/pro-v35-calc-tables-four-copies-refresh-error.png**

## Log

```
2026-11-21T01:09:29Z run 20261121T010648Z-v35-2439: variant=v35-calc-tables-four-copies data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T01:09:31Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T01:09:48Z Pro: updated v35-calc-tables-four-copies from the F64 workspace (16 files)
2026-11-21T01:09:49Z Pro: v35-calc-tables-four-copies is efd608fe-a1a6-4cac-9fa4-0d7057cd6624, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:10:08Z Pro: model size in memory before the refresh: None MB
2026-11-21T01:10:08Z Pro: standard refresh started
2026-11-21T01:23:40Z Pro: refresh failed (Failed) other
```
