# v19a-rfm-only

v19-pq-heavy-10m with only one of its five Power Query analyses: `PQ Customer RFM`, on the 10M data. The star schema still loads the 1M data, as in v19.

## What changed vs v19

- Removed the tables `PQ Customer Segments`, `PQ Top Products by Year`, `PQ Delivery Days` and `PQ Basket Pairs`, and the source queries only they used (`src Customer Heavy`, `src Product Heavy`, `src Orders Heavy`, `src OrderRows Heavy`) and the `BasketDataTag` parameter.
- `PQ Customer RFM`, `src Sales Heavy`, `fnLoadParquet` (no `Binary.Buffer`) and `HeavyDataTag` (`data-10m-v1`) are unchanged.

## Why

Finding 8 in `docs/lab-findings.md`: v19 fails on F64, PPU and Pro with "The M evaluation exceeded the memory limit ... 0x0000DEAD", and in every failed run `PQ Customer RFM` was the query still running. From Parquet the refresh peak at failure was 14 to 24 GB; from SQL on F64-NE, v19 failed with the same error at 1.1 to 2.3 GB total. Either the limit is per evaluation and the large Parquet peaks are the other analyses running at the same time, or the memory of the container that crashed is not counted in `mEnginePeakMemoryKB`.

With RFM alone, and with `maxParallelism` 1, nothing else runs in Power Query while RFM evaluates (the six star tables load in seconds on 1M).

## Expected effect

- If RFM alone fails with the same error, the limit is per evaluation and RFM on 10M exceeds it alone. The peak at failure, with nothing else running, bounds what one evaluation may use, unless the crashed container is not counted.
- If it refreshes, the v19 failure needs more than one analysis at a time, and the limit is on Power Query as a whole, not on one evaluation.

v19b-rfm-only-1m is the same model on 1M (`HeavyDataTag` `data-1m-v1`): the RFM memory at a tenth of the rows.

## Results

F64 queue `5ac6445b` (2026-11-23 to 24) and PPU queue `c166545c` (2026-11-24 to 25), 3 runs per setting.

| Capacity | Parallelism | Runs | Result | Peak MB at failure | Power Query MB | Duration |
|---|---|---|---|---|---|---|
| F64 | 1 | 3 | failed, M evaluation memory limit | 3,426 (3,318 to 3,492) | 3,421 (3,315 to 3,429) | 7.4 (7.3 to 7.7) min |
| F64 | 2 | 3 | failed, M evaluation memory limit | 3,471 (3,431 to 3,959) | 3,356 (3,315 to 3,843) | 6.9 (6.8 to 11.5) min |
| F64 | 6 | 3 | failed, M evaluation memory limit | 3,488 (3,471 to 3,491) | 3,373 (3,355 to 3,375) | 6.9 (6.9 to 8.9) min |
| PPU | 1 | 3 | failed, M evaluation memory limit | 3,461 (3,321 to 3,672) | 3,454 (3,317 to 3,582) | 24.0 (20.6 to 39.9) min |
| PPU | 2 | 3 | failed, M evaluation memory limit | 3,516 (3,512 to 3,605) | 3,400 (3,396 to 3,489) | 26.5 (16.4 to 28.6) min |
| PPU | 6 | 3 | failed, M evaluation memory limit | 3,523 (3,513 to 3,749) | 3,407 (3,397 to 3,633) | 19.9 (18.6 to 36.8) min |

RFM alone fails in all 18 runs, with nothing else running in Power Query and on a capacity with 100 GB per model. So the limit is per evaluation, and RFM on 10M exceeds it by itself; the 14 to 24 GB peaks of v19 were the other analyses running at the same time. The peak at failure (about 3.5 GB) does not give the size of the limit: v20's sorts use about 4.9 GB of Power Query memory in one evaluation and finish. Either the evaluation that crashed is not fully counted in the peak, or steps use memory differently (`docs/lab-findings.md`, finding 8).
