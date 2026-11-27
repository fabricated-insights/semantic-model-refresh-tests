# Harness run 20261120T231814Z-v25-2439

- Task: refresh
- Variant: v25-many-to-many
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 90aa75b9-d07e-4d6e-b337-998082577101
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 8 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request be984080-3f29-40ce-919b-7003bab411b8, 2026-11-20T23:19:26.053Z to 2026-11-20T23:27:11.357Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v25-many-to-many on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T23:18:55Z run 20261120T231814Z-v25-2439: variant=v25-many-to-many data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T23:18:57Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T23:19:14Z Pro: updated v25-many-to-many from the F64 workspace (13 files)
2026-11-20T23:19:15Z Pro: v25-many-to-many is 61112feb-5659-4f15-b98d-a38763ac31b2, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:19:25Z Pro: model size in memory before the refresh: None MB
2026-11-20T23:19:25Z Pro: standard refresh started
2026-11-20T23:27:27Z Pro: refresh refreshed (Completed) 
2026-11-20T23:27:27Z Pro: model size in memory right after the refresh: None MB
```
