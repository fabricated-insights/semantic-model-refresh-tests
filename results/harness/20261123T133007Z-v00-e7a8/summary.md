# Harness run 20261123T133007Z-v00-e7a8

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 652f3251-086e-4e5a-be59-6410d4d324ff
- Refresh parallelism requested: 6

## F2

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 11 min, CPU n/a, rows n/a, model 700 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 34d8a29a-0cea-4d7f-870d-a88f212097b9, 2026-11-23T13:33:19.78 to 2026-11-23T13:44:47.3, workspace at a5063ba, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v00-baseline on F2 data-10m-v1: refreshed, peak n/a (2026-11-23T13:29:29Z).
- Model size in memory when the full refresh started: 700 MB. The refresh may use the SKU maximum minus this: 2,366 MB on F2.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-23T13:32:38Z run 20261123T133007Z-v00-e7a8: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=e7a8ca52-c5ff-454e-9175-5dd58ad20e93
2026-11-23T13:32:48Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T13:32:50Z F2: v00-baseline is d5bd2831-6c52-4bdd-a667-69f292f70ca4, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T13:33:19Z F2: model size in memory before the refresh: 700.0 MB
2026-11-23T13:33:19Z F2: refresh started, request 34d8a29a-0cea-4d7f-870d-a88f212097b9
2026-11-23T13:45:02Z F2: refresh refreshed (Completed) 
2026-11-23T13:45:04Z F2: model size in memory right after the refresh: 700.0 MB
```
