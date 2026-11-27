# Harness run 20261121T152251Z-v20-c057

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 618b1f6f-3f27-485a-933e-c640f480179d
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_5682/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_5682/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T15:23:27Z run 20261121T152251Z-v20-c057: variant=v20-pq-sort data_tag=data-1m-v1 source_type=parquet targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T15:23:29Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T15:23:40Z F64-NE-api: updated v20-pq-sort from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet (12 files)
2026-11-21T15:25:11Z F64-NE-api: v20-pq-sort is 24584998-2f0b-4aa2-9a4e-3fac81630220, DataTag reads back data-1m-v1, SourceType parquet
2026-11-21T15:25:11Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T15:25:28Z F64-NE-api: model size in memory before the refresh: 65.3 MB
2026-11-21T15:25:29Z F64-NE-api: refresh started, request 96050ecc-4012-4e69-b151-4f7b2675f44c
2026-11-21T15:25:39Z F64-NE-api: refresh failed (Failed) other
2026-11-21T15:25:39Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T15:27:14Z F64-NE-api: ExecutionMetrics event found
2026-11-21T15:27:16Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
