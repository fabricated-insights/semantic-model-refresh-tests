# Harness run 20261121T142126Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: d919cd4c-196a-430a-8448-d50027435db8
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6592/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6592/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T14:24:02Z run 20261121T142126Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T14:24:04Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T14:24:41Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-21T14:26:12Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T14:26:12Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T14:26:41Z F64-NE-api: model size in memory before the refresh: 97.8 MB
2026-11-21T14:26:41Z F64-NE-api: refresh started, request b67795ac-0b03-45e2-86f9-8be5176a06cc
2026-11-21T14:27:06Z F64-NE-api: refresh failed (Failed) other
2026-11-21T14:27:06Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T14:28:42Z F64-NE-api: ExecutionMetrics event found
2026-11-21T14:28:44Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
