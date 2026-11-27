# Harness run 20261121T190143Z-v23-c057

- Task: refresh
- Variant: v23-dax-calc-tables
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: a4a6de18-9d42-4371-99eb-d1bd8e78ea8d
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6396/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6396/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T19:02:18Z run 20261121T190143Z-v23-c057: variant=v23-dax-calc-tables data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T19:02:21Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T19:02:26Z F64-NE-api: updated v23-dax-calc-tables from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (16 files)
2026-11-21T19:03:57Z F64-NE-api: v23-dax-calc-tables is be2a95ef-8bdc-4ba6-b841-ba3586d60351, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T19:03:57Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T19:04:13Z F64-NE-api: model size in memory before the refresh: 0.2 MB
2026-11-21T19:04:13Z F64-NE-api: refresh started, request fe7b4cd0-27ae-4379-816c-ae73cd83f999
2026-11-21T19:04:24Z F64-NE-api: refresh failed (Failed) other
2026-11-21T19:04:24Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T19:05:59Z F64-NE-api: ExecutionMetrics event found
2026-11-21T19:06:01Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
