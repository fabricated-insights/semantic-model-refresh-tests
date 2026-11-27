# Harness run 20261121T145801Z-v99q-c057

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 49929b8d-1e61-41bb-9052-c8fa21aac7df
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_7228/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_7228/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T14:58:39Z run 20261121T145801Z-v99q-c057: variant=v99q-customer-stats data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T14:58:42Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T14:59:18Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (17 files)
2026-11-21T15:00:49Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T15:00:49Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T15:01:25Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-21T15:01:25Z F64-NE-api: refresh started, request 4665ba6a-ccf7-4a14-930b-d303fc407af2
2026-11-21T15:01:50Z F64-NE-api: refresh failed (Failed) other
2026-11-21T15:01:50Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T15:03:25Z F64-NE-api: ExecutionMetrics event found
2026-11-21T15:03:27Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
