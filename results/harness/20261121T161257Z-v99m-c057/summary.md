# Harness run 20261121T161257Z-v99m-c057

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 190003ca-0c78-498e-8ed5-9f40e59fd03a
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_5629/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_5629/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T16:15:02Z run 20261121T161257Z-v99m-c057: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T16:15:04Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T16:15:24Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-21T16:16:55Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-21T16:16:55Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T16:17:15Z F64-NE-api: model size in memory before the refresh: 101.3 MB
2026-11-21T16:17:16Z F64-NE-api: refresh started, request b3b8928d-f3cd-4973-9315-307a5c5f6486
2026-11-21T16:17:26Z F64-NE-api: refresh failed (Failed) other
2026-11-21T16:17:26Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T16:20:02Z F64-NE-api: ExecutionMetrics event found
2026-11-21T16:20:05Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
