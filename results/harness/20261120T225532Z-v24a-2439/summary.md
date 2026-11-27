# Harness run 20261120T225532Z-v24a-2439

- Task: refresh
- Variant: v24a-second-fact
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: a335ad30-dbd9-4e0d-bccb-717aa1d0f48e
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 8 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 6cd3fa09-96d3-49f1-9077-d48a2fc862b9, 2026-11-20T22:56:41.777Z to 2026-11-20T23:04:15.577Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v24a-second-fact on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T22:56:08Z run 20261120T225532Z-v24a-2439: variant=v24a-second-fact data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T22:56:11Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T22:56:30Z Pro: updated v24a-second-fact from the F64 workspace (13 files)
2026-11-20T22:56:31Z Pro: v24a-second-fact is 1010796b-d670-4f9d-a35e-9823ea1138f1, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T22:56:41Z Pro: model size in memory before the refresh: None MB
2026-11-20T22:56:41Z Pro: standard refresh started
2026-11-20T23:04:42Z Pro: refresh refreshed (Completed) 
2026-11-20T23:04:42Z Pro: model size in memory right after the refresh: None MB
```
