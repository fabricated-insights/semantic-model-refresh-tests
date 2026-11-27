# Harness run 20261124T210204Z-v99i-c166

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 79a36fbc-79aa-4c33-b514-d256a7cdbd91
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 66 min, CPU n/a, rows n/a, model 663 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 531a502c-824c-47f9-baec-f5c64f008166, 2026-11-24T21:03:35.85 to 2026-11-24T22:09:57.217, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: refresh API
- No earlier harness run of v99i-buffer-stg-sales on PPU data-1m-v1.
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 541 MB. The refresh may use the SKU maximum minus this: 101,859 MB on PPU.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-24T21:02:48Z run 20261124T210204Z-v99i-c166: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-24T21:02:59Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-24T21:03:08Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-24T21:03:32Z PPU: model size in memory before the refresh: 540.6 MB
2026-11-24T21:03:35Z PPU: trace started (full)
2026-11-24T21:03:36Z PPU: refresh started, request 531a502c-824c-47f9-baec-f5c64f008166
2026-11-24T22:10:26Z PPU: refresh refreshed (Completed) 
2026-11-24T22:10:57Z PPU: the trace was lost after the refresh ended (OperationException: The '<eupi>7D7047E1-B5BC-41F7-BD89-11D1EAC6E770</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: 99ca31a6-d068-45a9-bc05-2da39ae0a46e
Date (UTC): 11/24/2026 10:10:56 PM

   at Microsoft.AnalysisServices.Core.Analysis); result and duration from the refresh API, no peak
2026-11-24T22:10:59Z PPU: model size in memory right after the refresh: 662.8 MB
```
