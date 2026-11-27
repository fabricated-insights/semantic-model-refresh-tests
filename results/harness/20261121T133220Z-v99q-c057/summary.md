# Harness run 20261121T133220Z-v99q-c057

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 9238f617-6fb6-4c5f-9e00-d0ed25152a0b
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6286/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6286/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T13:32:50Z run 20261121T133220Z-v99q-c057: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T13:32:53Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T13:33:30Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (17 files)
2026-11-21T13:35:01Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T13:35:01Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T13:35:30Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-21T13:35:30Z F64-NE-api: refresh started, request 80be45ad-5a3a-43e8-862c-d6690c421616
2026-11-21T13:35:55Z F64-NE-api: refresh failed (Failed) other
2026-11-21T13:35:56Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T13:36:45Z F64-NE-api: ExecutionMetrics event found
2026-11-21T13:36:47Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
