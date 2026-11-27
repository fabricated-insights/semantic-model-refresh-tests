# Harness run 20261120T200832Z-v18-2439

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 2f80c2dd-03c1-4f10-b834-bd235d4da87b
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 7 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request bab9c005-c379-42c9-8ef4-a2a55379c22c, 2026-11-20T20:11:44.033Z to 2026-11-20T20:19:10.62Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v18-pq-10m-summary on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T20:11:09Z run 20261120T200832Z-v18-2439: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T20:11:11Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T20:11:22Z Pro: updated v18-pq-10m-summary from the F64 workspace (13 files)
2026-11-20T20:11:24Z Pro: v18-pq-10m-summary is 45da3519-8fe1-4fbc-8ef6-9489829c8bb0, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T20:11:43Z Pro: model size in memory before the refresh: None MB
2026-11-20T20:11:43Z Pro: standard refresh started
2026-11-20T20:19:15Z Pro: refresh refreshed (Completed) 
2026-11-20T20:19:15Z Pro: model size in memory right after the refresh: None MB
```
