# Harness run 20261121T153655Z-v99o-c057

- Task: refresh
- Variant: v99o-sorts
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 41513516-f752-42bb-8dd9-d1f18da7071c
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_5859/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_5859/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T15:39:20Z run 20261121T153655Z-v99o-c057: variant=v99o-sorts data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T15:39:23Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T15:39:33Z F64-NE-api: updated v99o-sorts from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-21T15:41:04Z F64-NE-api: v99o-sorts is cb700bff-9d18-48b8-92d9-3119c94eb1ad, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-21T15:41:04Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T15:41:31Z F64-NE-api: model size in memory before the refresh: 99.0 MB
2026-11-21T15:41:31Z F64-NE-api: refresh started, request 56a82f33-37d8-43dd-893f-c4ad5602f94d
2026-11-21T15:41:41Z F64-NE-api: refresh failed (Failed) other
2026-11-21T15:41:42Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T15:43:17Z F64-NE-api: ExecutionMetrics event found
2026-11-21T15:43:19Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
