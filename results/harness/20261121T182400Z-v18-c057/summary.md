# Harness run 20261121T182400Z-v18-c057

- Task: refresh
- Variant: v18-pq-10m-summary
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 25ffdc42-9a37-4ad9-b78b-7ae3595082ff
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6994/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6994/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T18:26:49Z run 20261121T182400Z-v18-c057: variant=v18-pq-10m-summary data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T18:26:52Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T18:27:03Z F64-NE-api: updated v18-pq-10m-summary from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (13 files)
2026-11-21T18:28:34Z F64-NE-api: v18-pq-10m-summary is 37127252-994e-449c-81a8-0167affba946, DataTag reads back data-10m-v1, SourceType csv
2026-11-21T18:28:34Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T18:28:59Z F64-NE-api: model size in memory before the refresh: 0.0 MB
2026-11-21T18:28:59Z F64-NE-api: refresh started, request f951a5df-a2b0-45a9-8895-5afb67e8901e
2026-11-21T18:29:09Z F64-NE-api: refresh failed (Failed) other
2026-11-21T18:29:09Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T18:31:45Z F64-NE-api: ExecutionMetrics event found
2026-11-21T18:31:48Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
