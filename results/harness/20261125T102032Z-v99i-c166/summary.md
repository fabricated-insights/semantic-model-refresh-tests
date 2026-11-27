# Harness run 20261125T102032Z-v99i-c166

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: 99c3ff1c-5c53-4ee9-b063-2c55c6c6ed3f
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 74 min, CPU n/a, rows n/a, model 663 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request 2812cd10-8df2-46ca-a77f-5efaf9fec695, 2026-11-25T10:23:45.287 to 2026-11-25T11:37:53.783, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: refresh API
- Previous harness run of v99i-buffer-stg-sales on PPU data-1m-v1: refreshed, peak n/a (2026-11-25T04:27:16Z).
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 543 MB. The refresh may use the SKU maximum minus this: 101,857 MB on PPU.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-25T10:22:49Z run 20261125T102032Z-v99i-c166: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T10:23:04Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T10:23:13Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T10:23:41Z PPU: model size in memory before the refresh: 542.7 MB
2026-11-25T10:23:45Z PPU: trace started (full)
2026-11-25T10:23:45Z PPU: refresh started, request 2812cd10-8df2-46ca-a77f-5efaf9fec695
2026-11-25T11:38:11Z PPU: refresh refreshed (Completed) 
2026-11-25T11:38:42Z PPU: the trace was lost after the refresh ended (OperationException: The '<eupi>7E5AC4BF-D4D1-448F-918A-39352E2ED9C7</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: 837ef306-2865-4bf0-afbe-4e8881f96b4d
Date (UTC): 11/25/2026 11:38:41 AM

   at Microsoft.AnalysisServices.Core.Analysis); result and duration from the refresh API, no peak
2026-11-25T11:38:45Z PPU: model size in memory right after the refresh: 662.8 MB
```
