# Harness run 20261121T151639Z-v21-c057

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 8f885915-6643-4639-92b2-e765bedb2af5
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6365/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6365/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T15:17:24Z run 20261121T151639Z-v21-c057: variant=v21-pq-group-by data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T15:17:27Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T15:17:45Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (13 files)
2026-11-21T15:19:16Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-21T15:19:16Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T15:19:39Z F64-NE-api: model size in memory before the refresh: 92.1 MB
2026-11-21T15:19:39Z F64-NE-api: refresh started, request b253ffa5-987f-4da4-8192-a7e65591fa4f
2026-11-21T15:19:49Z F64-NE-api: refresh failed (Failed) other
2026-11-21T15:19:49Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T15:22:25Z F64-NE-api: ExecutionMetrics event found
2026-11-21T15:22:28Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
