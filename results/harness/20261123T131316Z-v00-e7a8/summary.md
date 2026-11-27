# Harness run 20261123T131316Z-v00-e7a8

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 442f9639-0fb0-414e-bf1b-3a9fa240ecb5
- Refresh parallelism requested: 6

## F2

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 11 min, CPU n/a, rows n/a, model 700 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 3ff00216-4958-4521-8e59-4c512c77ac83, 2026-11-23T13:18:17.38 to 2026-11-23T13:29:11.74, workspace at a5063ba, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v00-baseline on F2 data-10m-v1: refreshed, peak n/a (2026-11-13T09:06:00Z).
- Model size in memory when the full refresh started: 0 MB (after clearValues). The refresh may use the SKU maximum minus this: 3,066 MB on F2.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-23T13:15:25Z run 20261123T131316Z-v00-e7a8: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=e7a8ca52-c5ff-454e-9175-5dd58ad20e93
2026-11-23T13:15:37Z F2: update from Git eb585e4bb20f00c4f5196dab488d2b31c10568a2 -> a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T13:17:03Z F2: v00-baseline is d5bd2831-6c52-4bdd-a667-69f292f70ca4, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T13:17:36Z F2: model size in memory before the refresh: 66.2 MB
2026-11-23T13:17:36Z F2: refresh started, request fa8fc8e8-a9b3-4b38-af60-cef003cff814
2026-11-23T13:17:46Z F2: refresh refreshed (Completed) 
2026-11-23T13:18:17Z F2: model size after clearValues: 0.0 MB
2026-11-23T13:18:17Z F2: refresh started, request 3ff00216-4958-4521-8e59-4c512c77ac83
2026-11-23T13:29:29Z F2: refresh refreshed (Completed) 
2026-11-23T13:29:32Z F2: model size in memory right after the refresh: 700.0 MB
```
