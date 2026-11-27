# Harness run 20261121T160715Z-v99m-c057

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: e0dabfc4-06f1-4b73-854d-e8b4e4cb63af
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_5614/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_5614/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T16:07:49Z run 20261121T160715Z-v99m-c057: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T16:07:51Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T16:08:11Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (16 files)
2026-11-21T16:09:42Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T16:09:42Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T16:09:58Z F64-NE-api: model size in memory before the refresh: 101.3 MB
2026-11-21T16:09:58Z F64-NE-api: refresh started, request 0c7e5825-6ad2-46e3-839d-9301bd4ec934
2026-11-21T16:10:09Z F64-NE-api: refresh failed (Failed) other
2026-11-21T16:10:09Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T16:12:45Z F64-NE-api: ExecutionMetrics event found
2026-11-21T16:12:47Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
