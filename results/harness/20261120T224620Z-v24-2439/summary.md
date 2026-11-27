# Harness run 20261120T224620Z-v24-2439

- Task: refresh
- Variant: v24-bidirectional
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: c0a56569-5787-47bb-a46b-d9ce096987d5
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 7 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 1be590a9-1e10-4aaf-a4a2-65bbbe998a14, 2026-11-20T22:47:19.07Z to 2026-11-20T22:54:39.86Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v24-bidirectional on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T22:46:54Z run 20261120T224620Z-v24-2439: variant=v24-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T22:46:56Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T22:47:07Z Pro: updated v24-bidirectional from the F64 workspace (12 files)
2026-11-20T22:47:09Z Pro: v24-bidirectional is 2ffad2da-054f-4e22-a193-a672b0711d93, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:47:18Z Pro: model size in memory before the refresh: None MB
2026-11-20T22:47:19Z Pro: standard refresh started
2026-11-20T22:54:50Z Pro: refresh refreshed (Completed) 
2026-11-20T22:54:50Z Pro: model size in memory right after the refresh: None MB
```
