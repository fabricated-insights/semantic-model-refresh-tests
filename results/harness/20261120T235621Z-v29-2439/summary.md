# Harness run 20261120T235621Z-v29-2439

- Task: refresh
- Variant: v29-keys-as-text
- Data tag: data-10m-v1
- Targets: Pro
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 599b032e-e7c4-4921-9505-84506ee6bf9b
- Refresh parallelism requested: 6

## Pro

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 7 min, CPU n/a, rows n/a, model n/a (no size)
- Refresh request dbe5bbbb-d10a-4946-85af-853c63e9a18b, 2026-11-20T23:59:17.453Z to 2026-11-21T00:05:58.417Z, workspace at ?, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v29-keys-as-text on Pro data-10m-v1.
- No v00-baseline harness run with a measured peak on Pro data-10m-v1 to compare with.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-20T23:58:34Z run 20261120T235621Z-v29-2439: variant=v29-keys-as-text data_tag=data-10m-v1 source_type=parquet targets=['Pro'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=24398433-4cb5-45f2-abac-444f689f1622
2026-11-20T23:58:36Z Pro: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-20T23:58:56Z Pro: updated v29-keys-as-text from the F64 workspace (12 files)
2026-11-20T23:59:00Z Pro: v29-keys-as-text is ac88cedc-9084-411b-8388-2fd68c96a7ee, DataTag reads back data-10m-v1, SourceType parquet
2026-11-20T23:59:17Z Pro: model size in memory before the refresh: None MB
2026-11-20T23:59:17Z Pro: standard refresh started
2026-11-21T00:06:18Z Pro: refresh refreshed (Completed) 
2026-11-21T00:06:18Z Pro: model size in memory right after the refresh: None MB
```
