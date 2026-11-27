# Harness run 20261121T162856Z-v99q-c057

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: f8f4fa66-910d-477c-b1b0-1ec4aacfc6ad
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_5601/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_5601/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T16:29:19Z run 20261121T162856Z-v99q-c057: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T16:29:21Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T16:29:40Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (17 files)
2026-11-21T16:31:12Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-21T16:31:12Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T16:31:28Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-21T16:31:28Z F64-NE-api: refresh started, request 813b377d-c5ec-4ecf-bebc-f953e3a45d22
2026-11-21T16:31:38Z F64-NE-api: refresh failed (Failed) other
2026-11-21T16:31:39Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T16:33:13Z F64-NE-api: ExecutionMetrics event found
2026-11-21T16:33:16Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
