# Harness run 20261121T014730Z-v99n-2439

- Task: refresh
- Variant: v99n-text-staging
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 57c8cba4-8e2e-4857-b4f4-4a98bcf7bea5
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 52 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 81b716ef-fd2a-473f-937f-de13b131c22b, 2026-11-21T01:48:22.343Z to 2026-11-21T02:40:04.023Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v99n-text-staging on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-21T01:47:56Z run 20261121T014730Z-v99n-2439: variant=v99n-text-staging data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T01:47:58Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T01:48:07Z Pro: updated v99n-text-staging from the F64 workspace (16 files)
2026-11-21T01:48:11Z Pro: v99n-text-staging is 7a89f3dd-ca6e-4836-b3b2-383ccd224876, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T01:48:22Z Pro: model size in memory before the refresh: None MB
2026-11-21T01:48:22Z Pro: standard refresh started
2026-11-21T02:40:30Z Pro: refresh refreshed (Completed) 
2026-11-21T02:40:30Z Pro: model size in memory right after the refresh: None MB
```
