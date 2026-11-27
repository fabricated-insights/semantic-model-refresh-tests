# Harness run 20261121T201258Z-v21-c057

- Task: refresh
- Variant: v21-pq-group-by
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: e1f38332-d012-4838-b6a6-c98c5a8415af
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6419/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6419/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T20:15:47Z run 20261121T201258Z-v21-c057: variant=v21-pq-group-by data_tag=data-10m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T20:15:49Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T20:16:07Z F64-NE-api: updated v21-pq-group-by from GitHub 3da515c with DataTag data-10m-v1, SourceType parquet (13 files)
2026-11-21T20:17:38Z F64-NE-api: v21-pq-group-by is 43d9dae7-d39b-401d-83c8-505ef41c8c56, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T20:17:38Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T20:18:09Z F64-NE-api: model size in memory before the refresh: 92.1 MB
2026-11-21T20:18:10Z F64-NE-api: refresh started, request da76757c-dd1e-4af3-aba8-b422737671cf
2026-11-21T20:18:20Z F64-NE-api: refresh failed (Failed) other
2026-11-21T20:18:20Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T20:20:56Z F64-NE-api: ExecutionMetrics event found
2026-11-21T20:20:58Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
