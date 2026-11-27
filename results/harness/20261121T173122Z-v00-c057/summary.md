# Harness run 20261121T173122Z-v00-c057

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 790d3243-6117-47c1-b482-0c94ba350732
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6926/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6926/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T17:31:58Z run 20261121T173122Z-v00-c057: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T17:32:02Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T17:32:10Z F64-NE-api: updated v00-baseline from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (12 files)
2026-11-21T17:33:41Z F64-NE-api: v00-baseline is 39e2573f-bd29-438e-8f69-4eb7fb159b32, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T17:33:41Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T17:33:57Z F64-NE-api: model size in memory before the refresh: 66.2 MB
2026-11-21T17:33:57Z F64-NE-api: refresh started, request 826315fa-e761-4ed7-be04-24f4294579a0
2026-11-21T17:34:07Z F64-NE-api: refresh failed (Failed) other
2026-11-21T17:34:08Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T17:35:43Z F64-NE-api: ExecutionMetrics event found
2026-11-21T17:35:45Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
