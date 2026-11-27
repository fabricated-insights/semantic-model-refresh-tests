# Harness run 20261120T195852Z-v00-2439

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 6e3265c8-de47-4b62-83a1-ca819236448f
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 8 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 63f9483a-2b69-4f16-9132-47de0132c339, 2026-11-20T19:59:47.157Z to 2026-11-20T20:07:21.453Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v00-baseline on Pro data-10m-v1: refreshed, peak n/a (2026-11-18T11:23:00Z).
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T19:59:24Z run 20261120T195852Z-v00-2439: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T19:59:26Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T19:59:35Z Pro: updated v00-baseline from the F64 workspace (12 files)
2026-11-20T19:59:36Z Pro: v00-baseline is d617fd07-8a52-4fda-ab69-2b58d0426997, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T19:59:46Z Pro: model size in memory before the refresh: None MB
2026-11-20T19:59:47Z Pro: standard refresh started
2026-11-20T20:07:48Z Pro: refresh refreshed (Completed) 
2026-11-20T20:07:48Z Pro: model size in memory right after the refresh: None MB
```
