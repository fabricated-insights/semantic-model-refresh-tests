# Harness run 20261121T005737Z-v34-2439

- Task: refresh
- Variant: v34-auto-date-time-no-date-table
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: d5138776-5fa6-41ae-a818-185133c6180e
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 7 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 0f03630a-0461-41dd-bca1-34e5b3d98920, 2026-11-21T00:58:51.293Z to 2026-11-21T01:06:10.687Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v34-auto-date-time-no-date-table on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-21T00:58:13Z run 20261121T005737Z-v34-2439: variant=v34-auto-date-time-no-date-table data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T00:58:16Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T00:58:33Z Pro: updated v34-auto-date-time-no-date-table from the F64 workspace (18 files)
2026-11-21T00:58:36Z Pro: v34-auto-date-time-no-date-table is e7b5d152-c532-43e2-9408-761272f88a1c, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:58:51Z Pro: model size in memory before the refresh: None MB
2026-11-21T00:58:51Z Pro: standard refresh started
2026-11-21T01:06:22Z Pro: refresh refreshed (Completed) 
2026-11-21T01:06:22Z Pro: model size in memory right after the refresh: None MB
```
