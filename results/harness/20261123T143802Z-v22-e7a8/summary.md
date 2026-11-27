# Harness run 20261123T143802Z-v22-e7a8

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F2
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: 313333dd-2350-4594-901c-a7a3bb6810e6
- Refresh parallelism requested: 6

## F2

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 12 min, CPU n/a, rows n/a, model 1,030 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request d9a05dcb-aef8-429c-bbdd-70620df0f3b1, 2026-11-23T14:41:21.93 to 2026-11-23T14:53:28.373, workspace at a5063ba, DataTag read back data-10m-v1
- Numbers from: refresh API
- Previous harness run of v22-dax-calc-columns on F2 data-10m-v1: failed, peak n/a (2026-11-23T14:06:10Z).
  - **FLAG: result changed from failed to refreshed**
- No v00-baseline harness run with a measured peak on F2 data-10m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB (after clearValues). The refresh may use the SKU maximum minus this: 3,066 MB on F2.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-23T14:40:02Z run 20261123T143802Z-v22-e7a8: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=parquet targets=['F2'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=e7a8ca52-c5ff-454e-9175-5dd58ad20e93
2026-11-23T14:40:14Z F2: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T14:40:15Z F2: v22-dax-calc-columns is 2d65ac78-c741-4dcf-8f03-cf8f3686d10f, DataTag reads back data-10m-v1, SourceType parquet
2026-11-23T14:40:40Z F2: model size in memory before the refresh: 1030.5 MB
2026-11-23T14:40:40Z F2: refresh started, request 370d9562-6b1c-432c-9273-e47362c92ca2
2026-11-23T14:40:50Z F2: refresh refreshed (Completed) 
2026-11-23T14:41:21Z F2: model size after clearValues: 0.0 MB
2026-11-23T14:41:22Z F2: refresh started, request d9a05dcb-aef8-429c-bbdd-70620df0f3b1
2026-11-23T14:53:34Z F2: refresh refreshed (Completed) 
2026-11-23T14:53:37Z F2: model size in memory right after the refresh: 1030.5 MB
```
