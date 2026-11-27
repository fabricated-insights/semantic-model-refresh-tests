# Harness run 20261121T211717Z-v99o-c057

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 0a659487-1f07-4b3c-a2ff-80d27f7fe092
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6242/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6242/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T21:17:53Z run 20261121T211717Z-v99o-c057: variant=v99o-sorts data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T21:17:55Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T21:18:15Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (16 files)
2026-11-21T21:19:46Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-10m-v1, SourceType csv
2026-11-21T21:19:46Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T21:20:05Z F64-NE-api: model size in memory before the refresh: 99.0 MB
2026-11-21T21:20:05Z F64-NE-api: refresh started, request b3ef4426-99ac-4422-ae5e-c358e60e6cbc
2026-11-21T21:20:16Z F64-NE-api: refresh failed (Failed) other
2026-11-21T21:20:16Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T21:22:52Z F64-NE-api: ExecutionMetrics event found
2026-11-21T21:22:54Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
