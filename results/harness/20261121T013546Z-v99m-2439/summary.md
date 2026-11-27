# Harness run 20261121T013546Z-v99m-2439

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a3cb139a-6bff-4469-ac7f-1b21179e9fc6
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 8 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 52b9f715-1bd4-4dd5-a48d-d23d87de3dde, 2026-11-21T01:38:29.033Z to 2026-11-21T01:46:45.633Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v99m-baseline-pq on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-21T01:37:50Z run 20261121T013546Z-v99m-2439: variant=v99m-baseline-pq data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T01:37:53Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T01:38:10Z Pro: updated v99m-baseline-pq from the F64 workspace (16 files)
2026-11-21T01:38:13Z Pro: v99m-baseline-pq is 5a069a77-4a12-426b-9c17-c69217c2a77f, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:38:28Z Pro: model size in memory before the refresh: None MB
2026-11-21T01:38:28Z Pro: standard refresh started
2026-11-21T01:47:00Z Pro: refresh refreshed (Completed) 
2026-11-21T01:47:00Z Pro: model size in memory right after the refresh: None MB
```
