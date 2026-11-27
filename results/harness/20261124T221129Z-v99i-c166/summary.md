# Harness run 20261124T221129Z-v99i-c166

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 52c2838c-667e-4003-9b33-01ff28ff099b
- Refresh parallelism requested: 2

## PPU

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 48 min, CPU n/a, rows n/a, model 663 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 401b7f96-13ab-4a25-9df5-ade866fb6d48, 2026-11-24T22:12:45.473 to 2026-11-24T23:00:53.19, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: refresh API
- No earlier harness run of v99i-buffer-stg-sales on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 663 MB. The refresh may use the SKU maximum minus this: 101,737 MB on PPU.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-24T22:12:07Z run 20261124T221129Z-v99i-c166: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T22:12:20Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T22:12:21Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T22:12:41Z PPU: model size in memory before the refresh: 662.8 MB
2026-11-24T22:12:45Z PPU: trace started (full)
2026-11-24T22:12:45Z PPU: refresh started, request 401b7f96-13ab-4a25-9df5-ade866fb6d48
2026-11-24T23:01:03Z PPU: refresh refreshed (Completed) 
2026-11-24T23:01:34Z PPU: the trace was lost after the refresh ended (OperationException: The '<eupi>483D5D1D-C2E1-48C8-BB06-B00FDCA9E37E</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: 199423bc-084d-422e-91f4-1c781a506fe3
Date (UTC): 11/24/2026 11:01:33 PM

   at Microsoft.AnalysisServices.Core.Analysis); result and duration from the refresh API, no peak
2026-11-24T23:01:36Z PPU: model size in memory right after the refresh: 662.8 MB
```
