# Harness run 20261121T143409Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 21f778d7-4f69-4724-9a0e-64f748e8333f
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_5620/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_5620/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T14:34:47Z run 20261121T143409Z-v00-c057: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T14:34:51Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T14:35:02Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-21T14:36:33Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T14:36:33Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T14:36:50Z F64-NE-api: model size in memory before the refresh: 92.7 MB
2026-11-21T14:36:50Z F64-NE-api: refresh started, request c7524097-cc90-4ce5-9201-66e7e811d75a
2026-11-21T14:37:01Z F64-NE-api: refresh failed (Failed) other
2026-11-21T14:37:01Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T14:39:37Z F64-NE-api: ExecutionMetrics event found
2026-11-21T14:39:39Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
