# Harness run 20261121T183206Z-v18-c057

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: b315057f-4560-4c75-8d11-e313399f948f
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_7143/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_7143/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T18:35:24Z run 20261121T183206Z-v18-c057: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T18:35:27Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T18:35:33Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (13 files)
2026-11-21T18:37:05Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T18:37:05Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T18:37:30Z F64-NE-api: model size in memory before the refresh: 0.0 MB
2026-11-21T18:37:30Z F64-NE-api: refresh started, request 8e578947-0e93-4e77-9390-0bc756680731
2026-11-21T18:37:40Z F64-NE-api: refresh failed (Failed) other
2026-11-21T18:37:40Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T18:39:16Z F64-NE-api: ExecutionMetrics event found
2026-11-21T18:39:18Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
