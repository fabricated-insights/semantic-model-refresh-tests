# Harness run 20261121T000706Z-v30-2439

- Task: refresh
- Variant: v30-double-instead-of-fixed
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: d3eea67e-c87f-450c-8843-6482a6b894e6
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 7 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request 0a8b5c4d-9695-46ff-82fb-28de2434ceb3, 2026-11-21T00:10:35.153Z to 2026-11-21T00:17:07.057Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v30-double-instead-of-fixed on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-21T00:09:34Z run 20261121T000706Z-v30-2439: variant=v30-double-instead-of-fixed data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-21T00:09:37Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T00:10:12Z Pro: updated v30-double-instead-of-fixed from the F64 workspace (12 files)
2026-11-21T00:10:15Z Pro: v30-double-instead-of-fixed is f5ade11e-0d70-4124-9864-769370fc626d, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T00:10:34Z Pro: model size in memory before the refresh: None MB
2026-11-21T00:10:35Z Pro: standard refresh started
2026-11-21T00:17:36Z Pro: refresh refreshed (Completed) 
2026-11-21T00:17:36Z Pro: model size in memory right after the refresh: None MB
```
