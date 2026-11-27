# Harness run 20261121T154339Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 624649ca-e5bc-4ec7-89ed-25ef97cf95bc
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_5602/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_5602/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T15:44:13Z run 20261121T154339Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T15:44:16Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T15:44:51Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-21T15:46:22Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T15:46:22Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T15:47:02Z F64-NE-api: model size in memory before the refresh: 97.8 MB
2026-11-21T15:47:03Z F64-NE-api: refresh started, request dc1f5d6d-2987-4728-968a-7ee5d73b0035
2026-11-21T15:47:28Z F64-NE-api: refresh failed (Failed) other
2026-11-21T15:47:28Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T15:49:03Z F64-NE-api: ExecutionMetrics event found
2026-11-21T15:49:05Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
