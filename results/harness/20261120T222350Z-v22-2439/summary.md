# Harness run 20261120T222350Z-v22-2439

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: ef5d3e02-9ac4-4a0d-8502-d5f91512e373
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 7 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 764d7204-3c0a-416b-92c0-a05065042b48, 2026-11-20T22:26:57.19Z to 2026-11-20T22:33:36.787Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v22-dax-calc-columns on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T22:26:16Z run 20261120T222350Z-v22-2439: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T22:26:18Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T22:26:37Z Pro: updated v22-dax-calc-columns from the F64 workspace (12 files)
2026-11-20T22:26:39Z Pro: v22-dax-calc-columns is 1c294d69-ca0d-4f75-8938-a00dc5a173ae, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:26:56Z Pro: model size in memory before the refresh: None MB
2026-11-20T22:26:57Z Pro: standard refresh started
2026-11-20T22:33:58Z Pro: refresh refreshed (Completed) 
2026-11-20T22:33:58Z Pro: model size in memory right after the refresh: None MB
```
