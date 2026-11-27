# Harness run 20261125T032552Z-v99i-c166

- Task: refresh
- Variant: v99i-buffer-stg-sales
- Data tag: data-1m-v1
- Targets: PPU
- Expected commit: {"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"}
- Notebook run: f429b4da-9806-41fc-b19c-fa19938f0768
- Refresh parallelism requested: 1

## PPU

- Result: **refreshed** 
- Peak n/a, Power Query n/a, duration 59 min, CPU n/a, rows n/a, model 663 MB (INFO.STORAGETABLECOLUMNSEGMENTS + dictionaries (DAX))
- Refresh request b38091d9-c94a-4163-b087-d026f8e20d71, 2026-11-25T03:27:24.79 to 2026-11-25T04:26:35.607, workspace at 37f48ac, DataTag read back data-1m-v1
- Numbers from: refresh API
- Previous harness run of v99i-buffer-stg-sales on PPU data-1m-v1: refreshed, peak n/a (2026-11-24T22:10:57Z).
- No v00-baseline harness run with a measured peak on PPU data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 661 MB. The refresh may use the SKU maximum minus this: 101,739 MB on PPU.
- No peak measured (this capacity has no monitoring and the refresh gave no memory figure).

## Log

```
2026-11-25T03:26:43Z run 20261125T032552Z-v99i-c166: variant=v99i-buffer-stg-sales data_tag=data-1m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "37f48ac3922a7d064f6d40334be17a81b7c93d66"} pipeline_run=c166545c-394f-4d17-984c-ceacad6325dd
2026-11-25T03:26:54Z PPU: workspace already at 37f48ac3922a7d064f6d40334be17a81b7c93d66
2026-11-25T03:26:55Z PPU: v99i-buffer-stg-sales is c22581d6-175d-489e-b120-eb36a486ebd1, DataTag reads back data-1m-v1, SourceType parquet
2026-11-25T03:27:21Z PPU: model size in memory before the refresh: 660.7 MB
2026-11-25T03:27:24Z PPU: trace started (full)
2026-11-25T03:27:24Z PPU: refresh started, request b38091d9-c94a-4163-b087-d026f8e20d71
2026-11-25T04:26:45Z PPU: refresh refreshed (Completed) 
2026-11-25T04:27:16Z PPU: the trace was lost after the refresh ended (OperationException: The '<eupi>0F50DC12-4F01-455B-BFA1-0C5ECA6BE381</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: 33e247e8-3247-48f6-8435-2376c1b079cd
Date (UTC): 11/25/2026 4:27:16 AM

   at Microsoft.AnalysisServices.Core.AnalysisS); result and duration from the refresh API, no peak
2026-11-25T04:27:19Z PPU: model size in memory right after the refresh: 662.8 MB
```
