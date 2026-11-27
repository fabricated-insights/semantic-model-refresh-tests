# Harness run 20261121T145118Z-v99m-c057

- Task: refresh
- Variant: v99m-baseline-pq
- Data tag: data-1m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 02ea6b84-b2f2-4ade-8f2a-b461e750300a
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: TypeError: float() argument must be a string or a real number, not 'NoneType'

Traceback (most recent call last):
  File "/tmp/ipykernel_6926/2547196623.py", line 86, in <module>
    row = build_row(cap, head, tag, dataset_id, ref, logs)
  File "/tmp/ipykernel_6926/3168038973.py", line 69, in build_row
    "peak_mb": float(m["PeakMemMB"]), "pq_peak_mb": float(m["MEnginePeakMB"]),
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: float() argument must be a string or a real number, not 'NoneType'

```

## Log

```
2026-11-21T14:51:59Z run 20261121T145118Z-v99m-c057: variant=v99m-baseline-pq data_tag=data-1m-v1 source_type=parquet-nobuffer targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T14:52:02Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T14:52:21Z F64-NE-api: updated v99m-baseline-pq from GitHub 3da515c with DataTag data-1m-v1, SourceType parquet-nobuffer (16 files)
2026-11-21T14:53:52Z F64-NE-api: v99m-baseline-pq is c5cddf29-d8c0-424e-9442-8d4ad307f466, DataTag reads back data-1m-v1, SourceType parquet-nobuffer
2026-11-21T14:53:52Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-21T14:54:32Z F64-NE-api: model size in memory before the refresh: 101.3 MB
2026-11-21T14:54:32Z F64-NE-api: refresh started, request f71c13e2-880f-4312-bf0b-529db01371e9
2026-11-21T14:54:42Z F64-NE-api: refresh failed (Failed) other
2026-11-21T14:54:42Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T14:57:19Z F64-NE-api: ExecutionMetrics event found
2026-11-21T14:57:21Z STOPPED: TypeError: float() argument must be a string or a real number, not 'NoneType'
```
