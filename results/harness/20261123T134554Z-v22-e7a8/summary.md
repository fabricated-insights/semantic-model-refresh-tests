# Harness run 20261123T134554Z-v22-e7a8

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 7b7d41e1-9c15-4757-abae-2a06588b014a
- Refresh parallelism requested: 6

## F2

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 12 min, CPU n/a, rows n/a, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request b5001db5-edde-4b17-863d-7bcf3b7d5b4b, 2026-11-23T13:49:29.48 to 2026-11-23T14:01:38.853, workspace at a5063ba, DataTag read back data-10m-v1
- Numbers from: refresh API
- No earlier harness run of v22-dax-calc-columns on F2 data-10m-v1.
- No v00-baseline harness run with a measured peak on F2 data-10m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB (after clearValues). The refresh may use the SKU maximum minus this: 3,066 MB on F2.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-23T13:48:09Z run 20261123T134554Z-v22-e7a8: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=e7a8ca52-c5ff-454e-9175-5dd58ad20e93
2026-11-23T13:48:20Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T13:48:22Z F2: v22-dax-calc-columns is 2d65ac78-c741-4dcf-8f03-cf8f3686d10f, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T13:48:48Z F2: model size in memory before the refresh: 97.8 MB
2026-11-23T13:48:48Z F2: refresh started, request 763691b2-ecdf-4994-874b-8b20754a4c7b
2026-11-23T13:48:58Z F2: refresh refreshed (Completed) 
2026-11-23T13:49:29Z F2: model size after clearValues: 0.0 MB
2026-11-23T13:49:29Z F2: refresh started, request b5001db5-edde-4b17-863d-7bcf3b7d5b4b
2026-11-23T14:01:42Z F2: refresh refreshed (Completed) 
2026-11-23T14:01:44Z F2: model size in memory right after the refresh: 1030.5 MB
```
