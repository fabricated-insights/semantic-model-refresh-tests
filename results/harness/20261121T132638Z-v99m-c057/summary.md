# Harness run 20261121T132638Z-v99m-c057

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: b91ac6ba-daee-42a0-a9ba-589f3f1e4c88
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_5607/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_5607/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T13:27:11Z run 20261121T132638Z-v99m-c057: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T13:27:14Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T13:27:33Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-21T13:29:04Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-21T13:29:04Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T13:29:20Z F64-NE-api: model size in memory before the refresh: 136.1 MB
2026-11-21T13:29:20Z F64-NE-api: refresh started, request 5886f1f1-a8b2-4fda-9ef2-e4e20bd64634
2026-11-21T13:29:31Z F64-NE-api: refresh failed (Failed) other
2026-11-21T13:29:31Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T13:32:07Z F64-NE-api: ExecutionMetrics event found
2026-11-21T13:32:09Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
