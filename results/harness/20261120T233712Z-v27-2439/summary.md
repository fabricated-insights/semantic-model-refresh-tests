# Harness run 20261120T233712Z-v27-2439

- Task: refresh
- Variant: v27-high-cardinality-visuals
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 55c88007-c34c-4959-8731-7bf44cc4b35f
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 8 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 015cf5f3-0070-47a6-ac59-1de1b927d0d8, 2026-11-20T23:38:16.053Z to 2026-11-20T23:45:56.033Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v27-high-cardinality-visuals on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T23:37:44Z run 20261120T233712Z-v27-2439: variant=v27-high-cardinality-visuals data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T23:37:46Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T23:38:04Z Pro: updated v27-high-cardinality-visuals from the F64 workspace (12 files)
2026-11-20T23:38:05Z Pro: v27-high-cardinality-visuals is 747cf1df-8e4c-4923-80cf-8a35631068a1, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:38:15Z Pro: model size in memory before the refresh: None MB
2026-11-20T23:38:15Z Pro: standard refresh started
2026-11-20T23:46:17Z Pro: refresh refreshed (Completed) 
2026-11-20T23:46:17Z Pro: model size in memory right after the refresh: None MB
```
