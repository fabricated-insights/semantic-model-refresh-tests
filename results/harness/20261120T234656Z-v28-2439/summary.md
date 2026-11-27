# Harness run 20261120T234656Z-v28-2439

- Task: refresh
- Variant: v28-types-all-text
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 8f82ca0d-8465-49d1-bfc8-9967ee6b941b
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 7 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request d170a00f-da32-46b0-bf45-2ea2183a1d0f, 2026-11-20T23:48:40.347Z to 2026-11-20T23:55:35.87Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v28-types-all-text on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T23:48:05Z run 20261120T234656Z-v28-2439: variant=v28-types-all-text data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T23:48:09Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T23:48:26Z Pro: updated v28-types-all-text from the F64 workspace (12 files)
2026-11-20T23:48:29Z Pro: v28-types-all-text is 6391583e-bd04-41bb-9d15-92bd6c0a4db7, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:48:40Z Pro: model size in memory before the refresh: None MB
2026-11-20T23:48:40Z Pro: standard refresh started
2026-11-20T23:55:41Z Pro: refresh refreshed (Completed) 
2026-11-20T23:55:41Z Pro: model size in memory right after the refresh: None MB
```
