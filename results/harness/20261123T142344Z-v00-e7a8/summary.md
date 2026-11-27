# Harness run 20261123T142344Z-v00-e7a8

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: a3696972-5444-4f41-bb2b-b94b497d09ea
- Refresh parallelism requested: 6

## F2

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 10 min, CPU n/a, rows n/a, model 700 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 4b282a84-1206-46d5-b5ab-e419f289a28e, 2026-11-23T14:26:44.89 to 2026-11-23T14:37:14.04, workspace at a5063ba, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v00-baseline on F2 data-10m-v1: refreshed, peak n/a (2026-11-23T14:22:57Z).
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 2,366 MB on F2.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-23T14:26:09Z run 20261123T142344Z-v00-e7a8: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=e7a8ca52-c5ff-454e-9175-5dd58ad20e93
2026-11-23T14:26:19Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T14:26:20Z F2: v00-baseline is d5bd2831-6c52-4bdd-a667-69f292f70ca4, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T14:26:44Z F2: model size in memory before the refresh: 700.0 MB
2026-11-23T14:26:45Z F2: refresh started, request 4b282a84-1206-46d5-b5ab-e419f289a28e
2026-11-23T14:37:27Z F2: refresh refreshed (Completed) 
2026-11-23T14:37:29Z F2: model size in memory right after the refresh: 700.0 MB
```
