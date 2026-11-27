# Harness run 20261121T131110Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: ae11feba-2696-4ba6-bf9e-72e47d998a25
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_5802/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_5802/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T13:13:50Z run 20261121T131110Z-v00-c057: variant=v00-baseline data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T13:13:54Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T13:14:12Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-21T13:15:43Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-21T13:15:43Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T13:16:30Z F64-NE-api: model size in memory before the refresh: 92.7 MB
2026-11-21T13:16:30Z F64-NE-api: refresh started, request 132514c2-aac8-4217-98bb-cc1c37288459
2026-11-21T13:16:40Z F64-NE-api: refresh failed (Failed) other
2026-11-21T13:16:40Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T13:18:16Z F64-NE-api: ExecutionMetrics event found
2026-11-21T13:18:18Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
