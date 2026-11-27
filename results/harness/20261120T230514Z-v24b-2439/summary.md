# Harness run 20261120T230514Z-v24b-2439

- Task: refresh
- Variant: v24b-second-fact-bidirectional
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: f35f6c48-9888-40fa-8bd0-5769e4b1c464
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 8 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 987ca9af-66fd-487f-b449-49b32dcca491, 2026-11-20T23:09:48.477Z to 2026-11-20T23:17:25.59Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v24b-second-fact-bidirectional on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T23:08:50Z run 20261120T230514Z-v24b-2439: variant=v24b-second-fact-bidirectional data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T23:08:53Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T23:09:26Z Pro: updated v24b-second-fact-bidirectional from the F64 workspace (13 files)
2026-11-20T23:09:27Z Pro: v24b-second-fact-bidirectional is e87d1e39-81ef-459e-b57b-0271412bfa91, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:09:48Z Pro: model size in memory before the refresh: None MB
2026-11-20T23:09:48Z Pro: standard refresh started
2026-11-20T23:17:49Z Pro: refresh refreshed (Completed) 
2026-11-20T23:17:49Z Pro: model size in memory right after the refresh: None MB
```
