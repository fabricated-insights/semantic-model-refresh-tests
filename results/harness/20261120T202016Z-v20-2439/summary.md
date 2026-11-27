# Harness run 20261120T202016Z-v20-2439

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 1ccc07c7-e686-44f2-8222-7261f7e41ff2
- Refresh parallelism requested: 6

## Pro

- Result: **polltimeout** (other)
- Peak n/a, Power Query n/a, duration n/a, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 8f29f615-ef59-487b-a76c-6f835ef71da0, 2026-11-20T20:22:59.667Z to , workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v20-pq-sort on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

**Screenshot: the refresh error of v20-pq-sort on Pro in the service (semantic model > Refresh history > error details), saved as docs/screenshots/pro-v20-pq-sort-refresh-error.png**

## Log

```
2026-11-20T20:22:30Z run 20261120T202016Z-v20-2439: variant=v20-pq-sort data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T20:22:33Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T20:22:42Z Pro: updated v20-pq-sort from the F64 workspace (12 files)
2026-11-20T20:22:43Z Pro: v20-pq-sort is 9ba227b5-b6d9-4408-802d-1748ad2c3722, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T20:22:59Z Pro: model size in memory before the refresh: None MB
2026-11-20T20:22:59Z Pro: standard refresh started
2026-11-20T22:23:03Z Pro: refresh polltimeout (PollTimeout) other
```
