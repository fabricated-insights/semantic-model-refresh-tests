# Harness run 20261121T153214Z-v99o-c057

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: e8c638af-1a1f-41bb-8e4f-4e3f0b3917a3
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6439/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6439/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T15:32:46Z run 20261121T153214Z-v99o-c057: variant=v99o-sorts data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T15:32:49Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T15:33:00Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (16 files)
2026-11-21T15:34:31Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T15:34:31Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T15:34:49Z F64-NE-api: model size in memory before the refresh: 99.0 MB
2026-11-21T15:34:49Z F64-NE-api: refresh started, request 287c5710-22e3-4f70-961b-22437cc68957
2026-11-21T15:34:59Z F64-NE-api: refresh failed (Failed) other
2026-11-21T15:34:59Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T15:36:35Z F64-NE-api: ExecutionMetrics event found
2026-11-21T15:36:37Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
