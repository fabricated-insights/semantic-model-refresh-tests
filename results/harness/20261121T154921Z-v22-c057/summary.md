# Harness run 20261121T154921Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: bec38e34-97c3-44d2-a496-94bad896b093
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6843/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6843/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T15:49:57Z run 20261121T154921Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T15:50:00Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T15:50:18Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (12 files)
2026-11-21T15:51:49Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-21T15:51:49Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T15:52:06Z F64-NE-api: model size in memory before the refresh: 97.8 MB
2026-11-21T15:52:06Z F64-NE-api: refresh started, request 0656bdc2-a81d-4261-a9b0-d95c7971d5c1
2026-11-21T15:52:17Z F64-NE-api: refresh failed (Failed) other
2026-11-21T15:52:17Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T15:54:53Z F64-NE-api: ExecutionMetrics event found
2026-11-21T15:54:56Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
