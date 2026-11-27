# Harness run 20261123T140626Z-v00-e7a8

- Task: refresh
- Variant: v00-baseline
- Data tag: data-10m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 78ca4df8-be94-4d26-93e0-534710a96fa9
- Refresh parallelism requested: 6

## F2

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 12 min, CPU n/a, rows n/a, model 700 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 09b46b2e-68f7-4670-90f2-14e040eee558, 2026-11-23T14:10:44.197 to 2026-11-23T14:22:35.55, workspace at a5063ba, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v00-baseline on F2 data-10m-v1: refreshed, peak n/a (2026-11-23T13:45:02Z).
- Model size in memory when the full refresh started: 0 MB (after clearValues). The refresh may use the SKU maximum minus this: 3,066 MB on F2.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-23T14:09:23Z run 20261123T140626Z-v00-e7a8: variant=v00-baseline data_tag=data-10m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=e7a8ca52-c5ff-454e-9175-5dd58ad20e93
2026-11-23T14:09:30Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T14:09:32Z F2: v00-baseline is d5bd2831-6c52-4bdd-a667-69f292f70ca4, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T14:10:02Z F2: model size in memory before the refresh: 700.0 MB
2026-11-23T14:10:02Z F2: refresh started, request 6237baed-4435-4f58-a7b6-012b044c6971
2026-11-23T14:10:12Z F2: refresh refreshed (Completed) 
2026-11-23T14:10:44Z F2: model size after clearValues: 0.0 MB
2026-11-23T14:10:44Z F2: refresh started, request 09b46b2e-68f7-4670-90f2-14e040eee558
2026-11-23T14:22:56Z F2: refresh refreshed (Completed) 
2026-11-23T14:22:59Z F2: model size in memory right after the refresh: 700.0 MB
```
