# Harness run 20261120T232757Z-v26-2439

- Task: refresh
- Variant: v26-bad-dax
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: c33c8601-917a-4a76-a934-5d549237a6c3
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 7 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request df7602a4-1245-464c-8e56-eeea735a6e1b, 2026-11-20T23:28:44.747Z to 2026-11-20T23:36:03.187Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v26-bad-dax on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T23:28:22Z run 20261120T232757Z-v26-2439: variant=v26-bad-dax data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T23:28:24Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T23:28:33Z Pro: updated v26-bad-dax from the F64 workspace (12 files)
2026-11-20T23:28:34Z Pro: v26-bad-dax is fd7a0114-741d-460c-8d6e-3c5c90d18558, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:28:44Z Pro: model size in memory before the refresh: None MB
2026-11-20T23:28:44Z Pro: standard refresh started
2026-11-20T23:36:15Z Pro: refresh refreshed (Completed) 
2026-11-20T23:36:15Z Pro: model size in memory right after the refresh: None MB
```
