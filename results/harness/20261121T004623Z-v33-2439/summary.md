# Harness run 20261121T004623Z-v33-2439

- Task: refresh
- Variant: v33-auto-date-time
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: e5e53d42-5a7c-410d-ba28-a227a1bd3229
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 7 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 1ef08019-accc-4852-ad0d-24cb3796ee9f, 2026-11-21T00:49:15.56Z to 2026-11-21T00:56:41.797Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v33-auto-date-time on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-21T00:48:36Z run 20261121T004623Z-v33-2439: variant=v33-auto-date-time data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T00:48:38Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T00:48:57Z Pro: updated v33-auto-date-time from the F64 workspace (16 files)
2026-11-21T00:48:58Z Pro: v33-auto-date-time is 19dc9ffc-6b26-46b1-b855-4c4f620ad74b, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:49:15Z Pro: model size in memory before the refresh: None MB
2026-11-21T00:49:15Z Pro: standard refresh started
2026-11-21T00:56:46Z Pro: refresh refreshed (Completed) 
2026-11-21T00:56:46Z Pro: model size in memory right after the refresh: None MB
```
